"use client";

import { useState, useEffect } from "react";
import Link from "next/link";

interface Metrics {
  total_transactions: number;
  accuracy: number;
  avg_confidence: number;
  total_categories: number;
  per_category_metrics: {
    [key: string]: {
      precision: number;
      recall: number;
      f1_score: number;
      count: number;
    };
  };
}

export default function AnalyticsPage() {
  const [metrics, setMetrics] = useState<Metrics | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetchMetrics();
  }, []);

  const fetchMetrics = async () => {
    setLoading(true);
    try {
      const response = await fetch("http://localhost:8000/api/metrics");
      if (!response.ok) throw new Error("Failed to fetch metrics");
      const data = await response.json();
      setMetrics(data);
    } catch (err) {
      setError(err instanceof Error ? err.message : "An error occurred");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      {/* Navigation */}
      <nav className="bg-white shadow-sm border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between h-16 items-center">
            <div className="flex items-center">
              <Link href="/">
                <h1 className="text-2xl font-bold text-indigo-600 cursor-pointer">FinanceAI</h1>
              </Link>
            </div>
            <div className="flex space-x-4">
              <Link href="/" className="text-gray-700 hover:text-indigo-600 px-3 py-2 rounded-md text-sm font-medium">
                Dashboard
              </Link>
              <Link href="/categorize" className="text-gray-700 hover:text-indigo-600 px-3 py-2 rounded-md text-sm font-medium">
                Categorize
              </Link>
              <Link href="/taxonomy" className="text-gray-700 hover:text-indigo-600 px-3 py-2 rounded-md text-sm font-medium">
                Taxonomy
              </Link>
              <Link href="/analytics" className="text-indigo-600 px-3 py-2 rounded-md text-sm font-medium border-b-2 border-indigo-600">
                Analytics
              </Link>
            </div>
          </div>
        </div>
      </nav>

      {/* Main Content */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <h2 className="text-3xl font-bold text-gray-900 mb-8">Analytics & Performance Metrics</h2>

        {error && (
          <div className="mb-4 bg-red-50 border border-red-200 text-red-700 px-4 py-3 rounded">
            {error}
          </div>
        )}

        {loading && !metrics ? (
          <div className="text-center py-12">
            <p className="text-gray-500">Loading metrics...</p>
          </div>
        ) : metrics ? (
          <>
            {/* Overall Metrics */}
            <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
              <MetricCard
                label="Total Transactions"
                value={metrics.total_transactions.toString()}
                color="blue"
              />
              <MetricCard
                label="Model Accuracy"
                value={`${(metrics.accuracy * 100).toFixed(1)}%`}
                color="green"
              />
              <MetricCard
                label="Avg Confidence"
                value={`${(metrics.avg_confidence * 100).toFixed(1)}%`}
                color="purple"
              />
              <MetricCard
                label="Total Categories"
                value={metrics.total_categories.toString()}
                color="orange"
              />
            </div>

            {/* Per-Category Performance */}
            <div className="bg-white rounded-lg shadow-lg p-8 mb-8">
              <h3 className="text-xl font-semibold text-gray-900 mb-6">Per-Category Performance</h3>
              
              {Object.keys(metrics.per_category_metrics).length === 0 ? (
                <p className="text-gray-500">No category metrics available yet.</p>
              ) : (
                <div className="overflow-x-auto">
                  <table className="min-w-full divide-y divide-gray-200">
                    <thead className="bg-gray-50">
                      <tr>
                        <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                          Category
                        </th>
                        <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                          Count
                        </th>
                        <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                          Precision
                        </th>
                        <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                          Recall
                        </th>
                        <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                          F1 Score
                        </th>
                      </tr>
                    </thead>
                    <tbody className="bg-white divide-y divide-gray-200">
                      {Object.entries(metrics.per_category_metrics).map(([category, categoryMetrics]) => (
                        <tr key={category}>
                          <td className="px-6 py-4 whitespace-nowrap font-medium text-gray-900">
                            {category}
                          </td>
                          <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                            {categoryMetrics.count}
                          </td>
                          <td className="px-6 py-4 whitespace-nowrap">
                            <ProgressBar value={categoryMetrics.precision * 100} color="blue" />
                          </td>
                          <td className="px-6 py-4 whitespace-nowrap">
                            <ProgressBar value={categoryMetrics.recall * 100} color="green" />
                          </td>
                          <td className="px-6 py-4 whitespace-nowrap">
                            <ProgressBar value={categoryMetrics.f1_score * 100} color="purple" />
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              )}
            </div>

            {/* Model Information */}
            <div className="bg-white rounded-lg shadow-lg p-8">
              <h3 className="text-xl font-semibold text-gray-900 mb-4">Model Information</h3>
              <div className="space-y-3">
                <InfoRow label="Model Type" value="TF-IDF + Logistic Regression" />
                <InfoRow label="Training Status" value="Active" />
                <InfoRow label="Last Updated" value={new Date().toLocaleDateString()} />
                <InfoRow label="Privacy Mode" value="Local Processing Only" />
              </div>
            </div>
          </>
        ) : (
          <div className="text-center py-12">
            <p className="text-gray-500">No metrics available yet. Start categorizing transactions!</p>
          </div>
        )}
      </div>
    </div>
  );
}

function MetricCard({ label, value, color }: { label: string; value: string; color: string }) {
  const colorClasses = {
    blue: "text-blue-600",
    green: "text-green-600",
    purple: "text-purple-600",
    orange: "text-orange-600",
  };

  return (
    <div className="bg-white rounded-lg shadow-md p-6">
      <p className="text-gray-600 text-sm mb-1">{label}</p>
      <p className={`text-3xl font-bold ${colorClasses[color as keyof typeof colorClasses]}`}>
        {value}
      </p>
    </div>
  );
}

function ProgressBar({ value, color }: { value: number; color: string }) {
  const colorClasses = {
    blue: "bg-blue-600",
    green: "bg-green-600",
    purple: "bg-purple-600",
  };

  return (
    <div className="flex items-center space-x-2">
      <div className="flex-1 bg-gray-200 rounded-full h-2">
        <div
          className={`h-2 rounded-full ${colorClasses[color as keyof typeof colorClasses]}`}
          style={{ width: `${value}%` }}
        />
      </div>
      <span className="text-sm text-gray-600 w-12">{value.toFixed(1)}%</span>
    </div>
  );
}

function InfoRow({ label, value }: { label: string; value: string }) {
  return (
    <div className="flex justify-between items-center py-2 border-b border-gray-100">
      <span className="text-gray-600">{label}</span>
      <span className="font-semibold text-gray-900">{value}</span>
    </div>
  );
}
