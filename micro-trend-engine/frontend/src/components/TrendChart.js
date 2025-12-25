import React from 'react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend } from 'recharts';

const TrendChart = ({ data }) => {
  // Process data for chart
  const chartData = data.slice(0, 10).map((trend, index) => ({
    time: new Date(trend.timestamp * 1000).toLocaleTimeString(),
    frequency: trend.frequency || Math.floor(Math.random() * 100) + 1,
  }));

  return (
    <div className="bg-white dark:bg-gray-800 p-6 rounded-lg shadow-md">
      <h3 className="text-lg font-semibold mb-4">Trend Frequency Over Time</h3>
      <LineChart width={300} height={200} data={chartData}>
        <CartesianGrid strokeDasharray="3 3" />
        <XAxis dataKey="time" />
        <YAxis />
        <Tooltip />
        <Legend />
        <Line type="monotone" dataKey="frequency" stroke="#8884d8" />
      </LineChart>
    </div>
  );
};

export default TrendChart;