/**
 * Source citation component
 */

import React from 'react';
import { Source } from '../services/query.service';

interface SourceCitationProps {
    sources: Source[];
}

const SourceCitation: React.FC<SourceCitationProps> = ({ sources }) => {
    if (sources.length === 0) {
        return null;
    }

    return (
        <div className="mt-4 space-y-2">
            <h3 className="text-sm font-semibold text-gray-700">Sources:</h3>
            {sources.map((source, index) => (
                <div
                    key={index}
                    className="bg-gray-50 border border-gray-200 rounded-lg p-3"
                >
                    <div className="flex justify-between items-start mb-2">
                        <span className="text-xs font-medium text-gray-500">
                            Document #{source.document_id} - Chunk {source.chunk_index}
                        </span>
                        <span className="text-xs text-primary-600 font-medium">
                            {(source.similarity * 100).toFixed(1)}% match
                        </span>
                    </div>
                    <p className="text-sm text-gray-700 line-clamp-3">{source.content}</p>
                </div>
            ))}
        </div>
    );
};

export default SourceCitation;

