import React, { useContext, useState } from 'react';
import { MessageSquare, Send, Sparkles } from 'lucide-react';
import { KnowledgeContext } from '../context/KnowledgeContext';

const QuerySection = () => {
  const { submitQuery, isLoading } = useContext(KnowledgeContext);
  const [question, setQuestion] = useState('');

  const handleSubmit = async () => {
    if (!question.trim() || isLoading) return;
    
    await submitQuery(question);
    setQuestion('');
  };

  const handleKeyPress = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSubmit();
    }
  };

  const exampleQuestions = [
    "What are the main topics discussed in the documents?",
    "Summarize the key findings from the uploaded files",
    "What are the common themes across all documents?"
  ];

  const handleExampleClick = (exampleQuestion: string) => {
    setQuestion(exampleQuestion);
  };

  return (
    <div className="bg-white/90 backdrop-blur-sm rounded-2xl shadow-lg border border-gray-200/50 p-6 transition-all duration-300 hover:shadow-xl">
      <div className="flex items-center space-x-3 mb-6">
        <div className="p-2 bg-gradient-to-br from-purple-400 to-purple-600 rounded-lg">
          <MessageSquare className="h-5 w-5 text-white" />
        </div>
        <h2 className="text-xl font-semibold text-gray-900">Ask Questions</h2>
      </div>

      <div className="space-y-4">
        <div className="relative">
          <textarea
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            onKeyPress={handleKeyPress}
            placeholder="What would you like to know about your documents?"
            rows={4}
            className="w-full p-4 border border-gray-300 rounded-xl resize-none focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-all duration-200 placeholder-gray-500"
          />
          <div className="absolute bottom-3 right-3 text-xs text-gray-400">
            {question.length}/1000
          </div>
        </div>

        <button
          onClick={handleSubmit}
          disabled={!question.trim() || isLoading}
          className="w-full bg-gradient-to-r from-purple-500 to-purple-600 text-white py-3 px-6 rounded-xl font-medium transition-all duration-200 hover:from-purple-600 hover:to-purple-700 hover:shadow-lg hover:scale-[1.02] disabled:opacity-50 disabled:cursor-not-allowed disabled:transform-none flex items-center justify-center space-x-2"
        >
          {isLoading ? (
            <>
              <div className="w-4 h-4 border-2 border-white/30 border-t-white rounded-full animate-spin" />
              <span>Processing...</span>
            </>
          ) : (
            <>
              <Send className="h-4 w-4" />
              <span>Ask Question</span>
            </>
          )}
        </button>
      </div>

      <div className="mt-6 pt-6 border-t border-gray-200">
        <div className="flex items-center space-x-2 mb-3">
          <Sparkles className="h-4 w-4 text-amber-500" />
          <span className="text-sm font-medium text-gray-700">Try these examples:</span>
        </div>
        <div className="space-y-2">
          {exampleQuestions.map((example, index) => (
            <button
              key={index}
              onClick={() => handleExampleClick(example)}
              className="w-full text-left p-3 text-sm text-gray-600 bg-gray-50 hover:bg-gray-100 rounded-lg transition-colors duration-200 border border-transparent hover:border-gray-200"
            >
              {example}
            </button>
          ))}
        </div>
      </div>
    </div>
  );
};

export default QuerySection;