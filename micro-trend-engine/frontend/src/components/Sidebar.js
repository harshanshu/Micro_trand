import React from 'react';

const Sidebar = ({ currentView, setCurrentView, theme, toggleTheme }) => {
  return (
    <div className="w-64 bg-gray-800 text-white min-h-screen p-4">
      <h1 className="text-xl font-bold mb-6">Micro-Trend Engine</h1>
      <nav className="space-y-2">
        <button
          onClick={() => setCurrentView('dashboard')}
          className={`w-full text-left p-2 rounded hover:bg-gray-700 ${
            currentView === 'dashboard' ? 'bg-gray-700' : ''
          }`}
        >
          Dashboard
        </button>
        <button
          onClick={() => setCurrentView('search')}
          className={`w-full text-left p-2 rounded hover:bg-gray-700 ${
            currentView === 'search' ? 'bg-gray-700' : ''
          }`}
        >
          Domain Search
        </button>
        <button
          onClick={() => setCurrentView('about')}
          className={`w-full text-left p-2 rounded hover:bg-gray-700 ${
            currentView === 'about' ? 'bg-gray-700' : ''
          }`}
        >
          About
        </button>
      </nav>
      <button
        onClick={toggleTheme}
        className="mt-6 w-full p-2 bg-gray-700 rounded hover:bg-gray-600"
      >
        {theme === 'light' ? 'Dark Mode' : 'Light Mode'}
      </button>
    </div>
  );
};

export default Sidebar;