import React from 'react';

const Header = ({ theme, wsConnected, onRefresh }) => {
  return (
    <header className="mb-6 flex justify-between items-center">
      <div>
        <h1 className="text-3xl font-bold">Micro-Trend Detection Dashboard</h1>
        <p className="text-gray-600 dark:text-gray-400">Real-time trend analysis from social media</p>
      </div>
      <div className="flex items-center space-x-4">
        <div className={`flex items-center space-x-2 ${wsConnected ? 'text-green-500' : 'text-red-500'}`}>
          <div className={`w-3 h-3 rounded-full ${wsConnected ? 'bg-green-500' : 'bg-red-500'}`}></div>
          <span className="text-sm">{wsConnected ? 'Live' : 'Offline'}</span>
        </div>
        <button
          onClick={onRefresh}
          className="bg-blue-500 text-white px-4 py-2 rounded hover:bg-blue-600 transition duration-200"
        >
          Refresh
        </button>
      </div>
    </header>
  );
};

export default Header;