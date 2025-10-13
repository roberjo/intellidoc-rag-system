/**
 * Document service
 */

import api from './api';

export interface Document {
    id: number;
    filename: string;
    file_type: string;
    file_size: number;
    status: 'processing' | 'completed' | 'failed';
    error_message?: string;
    metadata: Record<string, any>;
    upload_date: string;
    processed_at?: string;
    chunk_count: number;
}

export interface DocumentList {
    documents: Document[];
    total: number;
}

export interface DocumentUploadResponse {
    id: number;
    filename: string;
    file_type: string;
    file_size: number;
    status: string;
    message: string;
}

class DocumentService {
    async uploadDocument(file: File): Promise<DocumentUploadResponse> {
        const formData = new FormData();
        formData.append('file', file);

        const response = await api.post<DocumentUploadResponse>(
            '/documents/upload',
            formData,
            {
                headers: {
                    'Content-Type': 'multipart/form-data',
                },
            }
        );

        return response.data;
    }

    async listDocuments(): Promise<DocumentList> {
        const response = await api.get<DocumentList>('/documents');
        return response.data;
    }

    async getDocument(id: number): Promise<Document> {
        const response = await api.get<Document>(`/documents/${id}`);
        return response.data;
    }

    async deleteDocument(id: number): Promise<void> {
        await api.delete(`/documents/${id}`);
    }

    formatFileSize(bytes: number): string {
        if (bytes === 0) return '0 Bytes';
        const k = 1024;
        const sizes = ['Bytes', 'KB', 'MB', 'GB'];
        const i = Math.floor(Math.log(bytes) / Math.log(k));
        return Math.round(bytes / Math.pow(k, i) * 100) / 100 + ' ' + sizes[i];
    }
}

export default new DocumentService();

