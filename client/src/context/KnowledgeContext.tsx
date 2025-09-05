import React, { createContext, useState, ReactNode } from 'react';

interface KnowledgeContextType {
  response: string;
  isLoading: boolean;
  error: string;
  uploadFiles: (files: File[]) => Promise<void>;
  submitQuery: (question: string) => Promise<void>;
  uploadSuccess: boolean;
}

export const KnowledgeContext = createContext<KnowledgeContextType>({
  response: '',
  isLoading: false,
  error: '',
  uploadFiles: async () => {},
  submitQuery: async () => {},
  uploadSuccess: false,
});

interface KnowledgeProviderProps {
  children: ReactNode;
}

const API_URL = import.meta.env.VITE_API_URL;

export const KnowledgeProvider: React.FC<KnowledgeProviderProps> = ({ children }) => {
  const [response, setResponse] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState('');
  const [uploadSuccess, setUploadSuccess] = useState(false);

  const uploadFiles = async (files: File[]) => {
    const formData = new FormData();
    files.forEach(file => formData.append('file', file));

    try {
      setError('');
      const response = await fetch(`${API_URL}/upload`, {
        method: 'POST',
        body: formData
      });
      
      const result = await response.json();
      
      if (response.ok) {
        setUploadSuccess(true);
        setTimeout(() => setUploadSuccess(false), 3000);
      } else {
        setError(result.error || 'Upload failed');
      }
    } catch (error) {
      setError('Network error during upload');
      console.error('Upload error:', error);
    }
  };

  const submitQuery = async (question: string) => {
    setIsLoading(true);
    setError('');
    setResponse('');

    try {
      const response = await fetch(`${API_URL}/query`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ question })
      });

      const result = await response.json();
      
      if (response.ok) {
        setResponse(result.response || 'No response received');
      } else {
        setError(result.error || 'Query failed');
      }
    } catch (error) {
      setError('Network error during query');
      console.error('Query error:', error);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <KnowledgeContext.Provider value={{
      response,
      isLoading,
      error,
      uploadFiles,
      submitQuery,
      uploadSuccess
    }}>
      {children}
    </KnowledgeContext.Provider>
  );
};
