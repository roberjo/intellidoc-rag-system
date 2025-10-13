/**
 * Query service for RAG
 */

import api from './api';

export interface Source {
    chunk_index: number;
    document_id: number;
    content: string;
    similarity: number;
}

export interface QueryResponse {
    query: string;
    response: string;
    sources: Source[];
    metadata: {
        chunks_retrieved: number;
        chunks_used: number;
        confidence: number;
        model: string;
        threshold: number;
    };
}

export interface QueryRequest {
    query: string;
    top_k?: number;
    similarity_threshold?: number;
    filter_metadata?: Record<string, any>;
}

class QueryService {
    async query(request: QueryRequest): Promise<QueryResponse> {
        const response = await api.post<QueryResponse>('/query', request);
        return response.data;
    }

    async *streamQuery(request: QueryRequest): AsyncGenerator<any, void, unknown> {
        const token = localStorage.getItem('access_token');
        const apiUrl = process.env.REACT_APP_API_URL || 'http://localhost:8000';

        const response = await fetch(`${apiUrl}/query/stream`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${token}`,
            },
            body: JSON.stringify(request),
        });

        if (!response.ok) {
            throw new Error('Stream request failed');
        }

        const reader = response.body?.getReader();
        const decoder = new TextDecoder();

        if (!reader) {
            throw new Error('No reader available');
        }

        try {
            while (true) {
                const { done, value } = await reader.read();

                if (done) break;

                const chunk = decoder.decode(value);
                const lines = chunk.split('\n');

                for (const line of lines) {
                    if (line.startsWith('data: ')) {
                        const data = line.slice(6);

                        if (data === '[DONE]') {
                            return;
                        }

                        try {
                            const parsed = JSON.parse(data);
                            yield parsed;
                        } catch (e) {
                            // Skip invalid JSON
                        }
                    }
                }
            }
        } finally {
            reader.releaseLock();
        }
    }
}

export default new QueryService();

