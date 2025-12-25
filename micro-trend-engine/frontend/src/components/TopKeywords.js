import React from 'react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip } from 'recharts';

const TopKeywords = ({ data }) => {
  if (!data || !Array.isArray(data)) {
    return (
      <div className="bg-white dark:bg-gray-800 p-6 rounded-lg shadow-md">
        <h3 className="text-lg font-semibold mb-4">Top Keywords</h3>
        <div>Loading keywords...</div>
      </div>
    );
  }

  const chartData = data.slice(0, 5).map(item => ({
    keyword: item.key,
    count: item.doc_count,
  }));

  return (
    <div className="bg-white dark:bg-gray-800 p-6 rounded-lg shadow-md">
      <h3 className="text-lg font-semibold mb-4">Top Keywords</h3>
      <BarChart width={300} height={200} data={chartData}>
        <CartesianGrid strokeDasharray="3 3" />
        <XAxis dataKey="keyword" />
        <YAxis />
        <Tooltip />
        <Bar dataKey="count" fill="#82ca9d" />
      </BarChart>
    </div>
  );
};

export default TopKeywords;