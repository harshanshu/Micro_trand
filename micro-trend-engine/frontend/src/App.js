import React, { useState, useEffect, useCallback } from 'react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, BarChart, Bar, PieChart, Pie, Cell } from 'recharts';
import './App.css';

const COLORS = ['#0088FE', '#00C49F', '#FFBB28', '#FF8042'];

function App() {
  const [currentView, setCurrentView] = useState('dashboard');
  const [latestTrends, setLatestTrends] = useState([]);
  const [topKeywords, setTopKeywords] = useState([]);
  const [sentiment, setSentiment] = useState([]);
  const [searchTerm, setSearchTerm] = useState('');
  const [searchResults, setSearchResults] = useState([]);
  const [theme, setTheme] = useState('light');
  const [loading, setLoading] = useState(false);
  const [wsConnected, setWsConnected] = useState(false);

  const connectWebSocket = useCallback(() => {
    const ws = new WebSocket('ws://localhost:8000/ws/trends');
    
    ws.onopen = () => {
      console.log('WebSocket connected');
      setWsConnected(true);
    };
    
    ws.onmessage = (event) => {
      const data = JSON.parse(event.data);
      if (data.type === 'latest_trends') {
        setLatestTrends(data.data);
      }
    };
    
    ws.onclose = () => {
      console.log('WebSocket disconnected');
      setWsConnected(false);
      // Reconnect after 5 seconds
      setTimeout(connectWebSocket, 5000);
    };
    
    ws.onerror = (error) => {
      console.error('WebSocket error:', error);
      setWsConnected(false);
    };
  }, []);

  const fetchTopKeywords = useCallback(async () => {
    try {
      const response = await fetch('http://localhost:8000/trends/top');
      const data = await response.json();
      setTopKeywords(data.top_keywords || []);
    } catch (error) {
      console.error('Error fetching top keywords:', error);
    }
  }, []);

  const fetchSentiment = useCallback(async () => {
    try {
      const response = await fetch('http://localhost:8000/trends/sentiment');
      const data = await response.json();
      setSentiment(data.sentiment || []);
    } catch (error) {
      console.error('Error fetching sentiment:', error);
    }
  }, []);

  const fetchLatestTrends = useCallback(async () => {
    try {
      const response = await fetch('http://localhost:8000/trends/latest');
      const data = await response.json();
      setLatestTrends(data.trends || []);
    } catch (error) {
      console.error('Error fetching latest trends:', error);
    }
  }, []);

  const fetchData = useCallback(async () => {
    setLoading(true);
    try {
      await Promise.all([fetchLatestTrends(), fetchTopKeywords(), fetchSentiment()]);
    } catch (error) {
      console.error('Error fetching data:', error);
    }
    setLoading(false);
  }, [fetchLatestTrends, fetchTopKeywords, fetchSentiment]);

  useEffect(() => {
    fetchData();
    connectWebSocket();
    
    // Auto-refresh every 30 seconds
    const interval = setInterval(() => {
      if (!loading) {
        fetchTopKeywords();
        fetchSentiment();
      }
    }, 30000);
    
    return () => clearInterval(interval);
  }, [fetchData, connectWebSocket, loading, fetchTopKeywords, fetchSentiment]);

  const handleSearch = async () => {
    if (!searchTerm.trim()) return;
    setLoading(true);
    try {
      const response = await fetch(`http://localhost:8000/search/domain?query=${encodeURIComponent(searchTerm)}`);
      const data = await response.json();
      setSearchResults(data.trends || []);
      setCurrentView('search');
    } catch (error) {
      console.error('Error searching:', error);
    }
    setLoading(false);
  };

  const toggleTheme = () => {
    setTheme(theme === 'light' ? 'dark' : 'light');
  };

  const renderDashboard = () => (
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      <div className="bg-white dark:bg-gray-800 p-6 rounded-lg shadow-md">
        <h3 className="text-lg font-semibold mb-4">Trend Frequency Over Time</h3>
        <LineChart width={300} height={200} data={latestTrends.slice(0, 10)}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="timestamp" />
          <YAxis />
          <Tooltip />
          <Legend />
          <Line type="monotone" dataKey="frequency" stroke="#8884d8" />
        </LineChart>
      </div>
      <div className="bg-white dark:bg-gray-800 p-6 rounded-lg shadow-md">
        <h3 className="text-lg font-semibold mb-4">Top Keywords</h3>
        <BarChart width={300} height={200} data={topKeywords.slice(0, 5)}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="key" />
          <YAxis />
          <Tooltip />
          <Bar dataKey="doc_count" fill="#82ca9d" />
        </BarChart>
      </div>
      <div className="bg-white dark:bg-gray-800 p-6 rounded-lg shadow-md">
        <h3 className="text-lg font-semibold mb-4">Sentiment Distribution</h3>
        <PieChart width={300} height={200}>
          <Pie data={sentiment} cx={150} cy={100} labelLine={false} label={({ name, percent }) => `${name} ${(percent * 100).toFixed(0)}%`} outerRadius={80} fill="#8884d8" dataKey="doc_count">
            {sentiment.map((entry, index) => <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />)}
          </Pie>
          <Tooltip />
        </PieChart>
      </div>
    </div>
  );

  const renderSearch = () => (
    <div className="max-w-4xl mx-auto">
      <div className="mb-6">
        <input
          type="text"
          placeholder="Search by domain or topic..."
          value={searchTerm}
          onChange={(e) => setSearchTerm(e.target.value)}
          onKeyPress={(e) => e.key === 'Enter' && handleSearch()}
          className="w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
        />
        <button onClick={handleSearch} className="mt-2 w-full bg-blue-500 text-white p-3 rounded-lg hover:bg-blue-600 transition duration-200">
          Search
        </button>
      </div>
      {loading && <div className="text-center">Loading...</div>}
      {searchResults.length > 0 && (
        <div className="bg-white dark:bg-gray-800 p-6 rounded-lg shadow-md">
          <h3 className="text-xl font-semibold mb-4">Search Results for "{searchTerm}"</h3>
          <ul className="space-y-2">
            {searchResults.map((trend, index) => (
              <li key={index} className="p-4 border border-gray-200 rounded">
                <strong>{trend.keywords}</strong> - Frequency: {trend.frequency} - Sentiment: {trend.sentiment}
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );

  const renderAbout = () => (
    <div className="max-w-4xl mx-auto bg-white dark:bg-gray-800 p-6 rounded-lg shadow-md">
      <h2 className="text-2xl font-bold mb-4">About Micro-Trend Detection Engine</h2>
      <p className="mb-4">This project analyzes real-time social media data from Twitter and Reddit to detect emerging micro-trends.</p>
      <h3 className="text-xl font-semibold mb-2">Features:</h3>
      <ul className="list-disc list-inside space-y-1">
        <li>Real-time data ingestion using Kafka</li>
        <li>Stream processing with Apache Spark</li>
        <li>Search by domain with keyword expansion</li>
        <li>Interactive dashboard with charts</li>
      </ul>
    </div>
  );

  return (
    <div className={`min-h-screen ${theme === 'dark' ? 'bg-gray-900 text-white' : 'bg-gray-100 text-gray-900'}`}>
      <div className="flex">
        {/* Sidebar */}
        <div className="w-64 bg-gray-800 text-white min-h-screen p-4">
          <h1 className="text-xl font-bold mb-6">Micro-Trend Engine</h1>
          <nav className="space-y-2">
            <button onClick={() => setCurrentView('dashboard')} className="w-full text-left p-2 rounded hover:bg-gray-700">Dashboard</button>
            <button onClick={() => setCurrentView('search')} className="w-full text-left p-2 rounded hover:bg-gray-700">Domain Search</button>
            <button onClick={() => setCurrentView('about')} className="w-full text-left p-2 rounded hover:bg-gray-700">About</button>
          </nav>
          <button onClick={toggleTheme} className="mt-6 w-full p-2 bg-gray-700 rounded hover:bg-gray-600">
            {theme === 'light' ? 'Dark Mode' : 'Light Mode'}
          </button>
        </div>
        {/* Main Content */}
        <div className="flex-1 p-6">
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
              <button onClick={fetchData} className="bg-blue-500 text-white px-4 py-2 rounded hover:bg-blue-600 transition duration-200">
                Refresh
              </button>
            </div>
          </header>
          {currentView === 'dashboard' && renderDashboard()}
          {currentView === 'search' && renderSearch()}
          {currentView === 'about' && renderAbout()}
        </div>
      </div>
    </div>
  );
}

export default App;