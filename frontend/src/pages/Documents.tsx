/**
 * Documents page
 */

import React, { useState, useEffect } from 'react';
import Layout from '../components/Layout';
import DocumentUpload from '../components/DocumentUpload';
import DocumentList from '../components/DocumentList';
import documentService, { Document } from '../services/document.service';

const Documents: React.FC = () => {
    const [documents, setDocuments] = useState<Document[]>([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        loadDocuments();
    }, []);

    const loadDocuments = async () => {
        try {
            setLoading(true);
            const data = await documentService.listDocuments();
            setDocuments(data.documents);
        } catch (error) {
            console.error('Failed to load documents:', error);
        } finally {
            setLoading(false);
        }
    };

    const handleDelete = async (id: number) => {
        if (window.confirm('Are you sure you want to delete this document?')) {
            try {
                await documentService.deleteDocument(id);
                loadDocuments();
            } catch (error) {
                console.error('Failed to delete document:', error);
                alert('Failed to delete document');
            }
        }
    };

    return (
        <Layout>
            <div className="px-4 sm:px-0">
                <h1 className="text-3xl font-bold text-gray-900">Documents</h1>
                <p className="mt-2 text-sm text-gray-700">
                    Upload and manage your document collection.
                </p>
            </div>

            {/* Upload Section */}
            <div className="mt-8">
                <DocumentUpload onUploadSuccess={loadDocuments} />
            </div>

            {/* Documents List */}
            <div className="mt-8">
                <h2 className="text-lg font-medium text-gray-900 mb-4">Your Documents</h2>
                {loading ? (
                    <div className="text-center py-12">
                        <div className="inline-block animate-spin rounded-full h-8 w-8 border-b-2 border-primary-600"></div>
                        <p className="mt-2 text-sm text-gray-500">Loading documents...</p>
                    </div>
                ) : (
                    <DocumentList documents={documents} onDelete={handleDelete} />
                )}
            </div>
        </Layout>
    );
};

export default Documents;

