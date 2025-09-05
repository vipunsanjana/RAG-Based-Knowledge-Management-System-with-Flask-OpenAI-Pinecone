import React, { useContext } from 'react';
import { MessageCircle, AlertTriangle, CheckCircle } from 'lucide-react';
import { KnowledgeContext } from '../context/KnowledgeContext';

const ResponseSection = () => {
  const { response, isLoading, error } = useContext(KnowledgeContext);

  return (
    <div className="bg-white/90 backdrop-blur-sm rounded-2xl shadow-lg border border-gray-200/50 p-6 h-fit transition-all duration-300 hover:shadow-xl">
      <div className="flex items-center space-x-3 mb-6">
        <div className="p-2 bg-gradient-to-br from-indigo-400 to-indigo-600 rounded-lg">
          <MessageCircle className="h-5 w-5 text-white" />
        </div>
        <h2 className="text-xl font-semibold text-gray-900">Response</h2>
      </div>

      <div className="min-h-[200px]">
        {isLoading ? (
          <div className="flex flex-col items-center justify-center py-12 space-y-4">
            <div className="relative">
              <div className="w-12 h-12 border-4 border-blue-200 rounded-full"></div>
              <div className="w-12 h-12 border-4 border-blue-600 border-t-transparent rounded-full animate-spin absolute top-0 left-0"></div>
            </div>
            <p className="text-gray-600">Analyzing your documents...</p>
          </div>
        ) : error ? (
          <div className="flex items-start space-x-3 p-4 bg-red-50 border border-red-200 rounded-xl">
            <AlertTriangle className="h-5 w-5 text-red-500 mt-0.5 flex-shrink-0" />
            <div>
              <p className="text-sm font-medium text-red-800">Error</p>
              <p className="text-sm text-red-700 mt-1">{error}</p>
            </div>
          </div>
        ) : response ? (
          <div className="space-y-4">
            <div className="flex items-center space-x-2 text-emerald-600">
              <CheckCircle className="h-4 w-4" />
              <span className="text-sm font-medium">Response Generated</span>
            </div>
            <div className="prose prose-sm max-w-none">
              <div className="p-4 bg-gradient-to-br from-slate-50 to-blue-50 rounded-xl border border-gray-200">
                <p className="text-gray-800 leading-relaxed whitespace-pre-wrap">
                  {response}
                </p>
              </div>
            </div>
          </div>
        ) : (
          <div className="flex flex-col items-center justify-center py-12 space-y-4 text-gray-500">
            <div className="w-16 h-16 bg-gradient-to-br from-gray-100 to-gray-200 rounded-full flex items-center justify-center">
              <MessageCircle className="h-8 w-8 text-gray-400" />
            </div>
            <div className="text-center">
              <p className="font-medium">No questions asked yet</p>
              <p className="text-sm mt-1">Upload documents and ask questions to get started</p>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

export default ResponseSection;