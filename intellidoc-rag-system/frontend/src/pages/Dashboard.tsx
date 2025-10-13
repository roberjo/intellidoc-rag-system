/**
 * Dashboard page
 */

import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import Layout from '../components/Layout';
import documentService, { Document } from '../services/document.service';
import authService, { User } from '../services/auth.service';

const Dashboard: React.FC = () => {
    const navigate = useNavigate();
    const [user, setUser] = useState<User | null>(null);
    const [documents, setDocuments] = useState<Document[]>([]);
    const [stats, setStats] = useState({
        totalDocuments: 0,
        totalChunks: 0,
        completedDocuments: 0,
    });

    useEffect(() => {
        loadData();
    }, []);

    const loadData = async () => {
        try {
            const [userData, docsData] = await Promise.all([
                authService.getCurrentUser(),
                documentService.listDocuments(),
            ]);

            setUser(userData);
            setDocuments(docsData.documents);

            // Calculate stats
            const totalChunks = docsData.documents.reduce((sum, doc) => sum + doc.chunk_count, 0);
            const completedDocuments = docsData.documents.filter(doc => doc.status === 'completed').length;

            setStats({
                totalDocuments: docsData.total,
                totalChunks,
                completedDocuments,
            });
        } catch (error) {
            console.error('Failed to load dashboard data:', error);
        }
    };

    return (
        <Layout>
            <div className="px-4 sm:px-0">
                <h1 className="text-3xl font-bold text-gray-900">Dashboard</h1>
                <p className="mt-2 text-sm text-gray-700">
                    Welcome back{user ? `, ${user.email}` : ''}!
                </p>
            </div>

            {/* Stats */}
            <div className="mt-8 grid grid-cols-1 gap-5 sm:grid-cols-3">
                <div className="bg-white overflow-hidden shadow rounded-lg">
                    <div className="p-5">
                        <div className="flex items-center">
                            <div className="flex-shrink-0">
                                <svg
                                    className="h-6 w-6 text-gray-400"
                                    fill="none"
                                    viewBox="0 0 24 24"
                                    stroke="currentColor"
                                >
                                    <path
                                        strokeLinecap="round"
                                        strokeLinejoin="round"
                                        strokeWidth={2}
                                        d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"
                                    />
                                </svg>
                            </div>
                            <div className="ml-5 w-0 flex-1">
                                <dl>
                                    <dt className="text-sm font-medium text-gray-500 truncate">Total Documents</dt>
                                    <dd className="text-3xl font-semibold text-gray-900">{stats.totalDocuments}</dd>
                                </dl>
                            </div>
                        </div>
                    </div>
                </div>

                <div className="bg-white overflow-hidden shadow rounded-lg">
                    <div className="p-5">
                        <div className="flex items-center">
                            <div className="flex-shrink-0">
                                <svg
                                    className="h-6 w-6 text-gray-400"
                                    fill="none"
                                    viewBox="0 0 24 24"
                                    stroke="currentColor"
                                >
                                    <path
                                        strokeLinecap="round"
                                        strokeLinejoin="round"
                                        strokeWidth={2}
                                        d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2"
                                    />
                                </svg>
                            </div>
                            <div className="ml-5 w-0 flex-1">
                                <dl>
                                    <dt className="text-sm font-medium text-gray-500 truncate">Total Chunks</dt>
                                    <dd className="text-3xl font-semibold text-gray-900">{stats.totalChunks}</dd>
                                </dl>
                            </div>
                        </div>
                    </div>
                </div>

                <div className="bg-white overflow-hidden shadow rounded-lg">
                    <div className="p-5">
                        <div className="flex items-center">
                            <div className="flex-shrink-0">
                                <svg
                                    className="h-6 w-6 text-gray-400"
                                    fill="none"
                                    viewBox="0 0 24 24"
                                    stroke="currentColor"
                                >
                                    <path
                                        strokeLinecap="round"
                                        strokeLinejoin="round"
                                        strokeWidth={2}
                                        d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"
                                    />
                                </svg>
                            </div>
                            <div className="ml-5 w-0 flex-1">
                                <dl>
                                    <dt className="text-sm font-medium text-gray-500 truncate">Completed</dt>
                                    <dd className="text-3xl font-semibold text-gray-900">{stats.completedDocuments}</dd>
                                </dl>
                            </div>
                        </div>
                    </div>
                </div>
            </div>

            {/* Quick Actions */}
            <div className="mt-8">
                <h2 className="text-lg font-medium text-gray-900 mb-4">Quick Actions</h2>
                <div className="grid grid-cols-1 gap-4 sm:grid-cols-2">
                    <button
                        onClick={() => navigate('/documents')}
                        className="bg-white p-6 rounded-lg shadow hover:shadow-md transition-shadow text-left"
                    >
                        <h3 className="text-lg font-medium text-gray-900">Upload Documents</h3>
                        <p className="mt-2 text-sm text-gray-500">
                            Add new documents to your knowledge base
                        </p>
                    </button>

                    <button
                        onClick={() => navigate('/chat')}
                        className="bg-white p-6 rounded-lg shadow hover:shadow-md transition-shadow text-left"
                    >
                        <h3 className="text-lg font-medium text-gray-900">Ask Questions</h3>
                        <p className="mt-2 text-sm text-gray-500">
                            Query your documents using natural language
                        </p>
                    </button>
                </div>
            </div>

            {/* Recent Documents */}
            {documents.length > 0 && (
                <div className="mt-8">
                    <h2 className="text-lg font-medium text-gray-900 mb-4">Recent Documents</h2>
                    <div className="bg-white shadow overflow-hidden sm:rounded-md">
                        <ul className="divide-y divide-gray-200">
                            {documents.slice(0, 5).map((doc) => (
                                <li key={doc.id}>
                                    <div className="px-4 py-4 sm:px-6">
                                        <div className="flex items-center justify-between">
                                            <p className="text-sm font-medium text-primary-600 truncate">
                                                {doc.filename}
                                            </p>
                                            <div className="ml-2 flex-shrink-0 flex">
                                                <p className={`px-2 inline-flex text-xs leading-5 font-semibold rounded-full ${doc.status === 'completed' ? 'bg-green-100 text-green-800' :
                                                        doc.status === 'processing' ? 'bg-yellow-100 text-yellow-800' :
                                                            'bg-red-100 text-red-800'
                                                    }`}>
                                                    {doc.status}
                                                </p>
                                            </div>
                                        </div>
                                        <div className="mt-2 sm:flex sm:justify-between">
                                            <div className="sm:flex">
                                                <p className="flex items-center text-sm text-gray-500">
                                                    {doc.file_type.toUpperCase()} • {doc.chunk_count} chunks
                                                </p>
                                            </div>
                                            <div className="mt-2 flex items-center text-sm text-gray-500 sm:mt-0">
                                                <p>
                                                    {new Date(doc.upload_date).toLocaleDateString()}
                                                </p>
                                            </div>
                                        </div>
                                    </div>
                                </li>
                            ))}
                        </ul>
                    </div>
                </div>
            )}
        </Layout>
    );
};

export default Dashboard;

