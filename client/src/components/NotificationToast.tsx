import React, { useContext, useEffect, useState } from 'react';
import { Check, X } from 'lucide-react';
import { KnowledgeContext } from '../context/KnowledgeContext';

const NotificationToast = () => {
  const { uploadSuccess } = useContext(KnowledgeContext);
  const [show, setShow] = useState(false);

  useEffect(() => {
    if (uploadSuccess) {
      setShow(true);
      const timer = setTimeout(() => {
        setShow(false);
      }, 3000);
      return () => clearTimeout(timer);
    }
  }, [uploadSuccess]);

  if (!show) return null;

  return (
    <div className="fixed top-4 right-4 z-50 animate-in slide-in-from-top-2 duration-300">
      <div className="bg-white shadow-lg border border-gray-200 rounded-xl p-4 flex items-center space-x-3 max-w-sm">
        <div className="p-1 bg-emerald-100 rounded-full">
          <Check className="h-4 w-4 text-emerald-600" />
        </div>
        <p className="text-sm font-medium text-gray-900">Files uploaded successfully!</p>
        <button
          onClick={() => setShow(false)}
          className="p-1 hover:bg-gray-100 rounded-full transition-colors"
        >
          <X className="h-4 w-4 text-gray-500" />
        </button>
      </div>
    </div>
  );
};

export default NotificationToast;