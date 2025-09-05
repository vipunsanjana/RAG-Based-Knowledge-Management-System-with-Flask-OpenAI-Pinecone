import React from 'react';
import Header from './components/Header';
import FileUpload from './components/FileUpload';
import QuerySection from './components/QuerySection';
import ResponseSection from './components/ResponseSection';
import NotificationToast from './components/NotificationToast';
import { KnowledgeProvider } from './context/KnowledgeContext';

function App() {
  return (
    <KnowledgeProvider>
      <div className="min-h-screen bg-gradient-to-br from-slate-50 via-blue-50 to-indigo-100">
        {/* Background Pattern */}
        <div
          className="absolute inset-0 opacity-40 bg-[url(`data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='none' fillRule='evenodd'%3E%3Cg fill='%239C92AC' fillOpacity='0.05'%3E%3Ccircle cx='30' cy='30' r='4'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E`)]"
        ></div>

        {/* Main Content */}
        <div className="relative z-10">
          <Header />

          <main className="container mx-auto px-4 py-8 max-w-6xl">
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
              <div className="space-y-8">
                <FileUpload />
                <QuerySection />
              </div>

              <div>
                <ResponseSection />
              </div>
            </div>
          </main>
        </div>

        <NotificationToast />
      </div>
    </KnowledgeProvider>
  );
}

export default App;
