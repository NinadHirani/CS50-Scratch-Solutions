"use client";

import { useState } from "react";
import Link from "next/link";

export default function Home() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      {/* Navigation */}
      <nav className="bg-white shadow-sm border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between h-16 items-center">
            <div className="flex items-center">
              <h1 className="text-2xl font-bold text-indigo-600">FinanceAI</h1>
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
              <Link href="/analytics" className="text-gray-700 hover:text-indigo-600 px-3 py-2 rounded-md text-sm font-medium">
                Analytics
              </Link>
            </div>
          </div>
        </div>
      </nav>

      {/* Hero Section */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <div className="text-center mb-12">
          <h2 className="text-4xl font-bold text-gray-900 mb-4">
            AI-Powered Financial Transaction Categorization
          </h2>
          <p className="text-xl text-gray-600 max-w-3xl mx-auto">
            Automated, privacy-first transaction categorization with explainable AI. 
            No external APIs, complete data control, and continuous learning.
          </p>
        </div>

        {/* Feature Cards */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 mb-12">
          <FeatureCard
            title="Privacy First"
            description="All processing happens locally. Your financial data never leaves your system."
            icon="🔒"
          />
          <FeatureCard
            title="Explainable AI"
            description="Understand why each transaction was categorized with transparent AI insights."
            icon="🧠"
          />
          <FeatureCard
            title="Custom Taxonomy"
            description="Create and manage your own categories tailored to your needs."
            icon="📊"
          />
          <FeatureCard
            title="Continuous Learning"
            description="Provide feedback to improve model accuracy over time."
            icon="📈"
          />
          <FeatureCard
            title="High Accuracy"
            description="Advanced NLP models ensure precise categorization with confidence scores."
            icon="🎯"
          />
          <FeatureCard
            title="Batch Processing"
            description="Upload and categorize thousands of transactions in seconds."
            icon="⚡"
          />
        </div>

        {/* Quick Actions */}
        <div className="bg-white rounded-lg shadow-lg p-8">
          <h3 className="text-2xl font-bold text-gray-900 mb-6">Quick Actions</h3>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <Link href="/categorize">
              <button className="w-full bg-indigo-600 hover:bg-indigo-700 text-white font-semibold py-4 px-6 rounded-lg transition duration-200 shadow-md">
                Upload & Categorize Transactions
              </button>
            </Link>
            <Link href="/taxonomy">
              <button className="w-full bg-green-600 hover:bg-green-700 text-white font-semibold py-4 px-6 rounded-lg transition duration-200 shadow-md">
                Manage Categories
              </button>
            </Link>
            <Link href="/analytics">
              <button className="w-full bg-purple-600 hover:bg-purple-700 text-white font-semibold py-4 px-6 rounded-lg transition duration-200 shadow-md">
                View Analytics
              </button>
            </Link>
            <Link href="/feedback">
              <button className="w-full bg-orange-600 hover:bg-orange-700 text-white font-semibold py-4 px-6 rounded-lg transition duration-200 shadow-md">
                Provide Feedback
              </button>
            </Link>
          </div>
        </div>

        {/* Stats Section */}
        <div className="mt-12 grid grid-cols-1 md:grid-cols-4 gap-6">
          <StatCard label="Transactions Processed" value="0" />
          <StatCard label="Model Accuracy" value="0%" />
          <StatCard label="Categories" value="0" />
          <StatCard label="Avg Confidence" value="0%" />
        </div>
      </div>
    </div>
  );
}

function FeatureCard({ title, description, icon }: { title: string; description: string; icon: string }) {
  return (
    <div className="bg-white rounded-lg shadow-md p-6 hover:shadow-lg transition duration-200">
      <div className="text-4xl mb-4">{icon}</div>
      <h3 className="text-xl font-semibold text-gray-900 mb-2">{title}</h3>
      <p className="text-gray-600">{description}</p>
    </div>
  );
}

function StatCard({ label, value }: { label: string; value: string }) {
  return (
    <div className="bg-white rounded-lg shadow-md p-6">
      <p className="text-gray-600 text-sm mb-1">{label}</p>
      <p className="text-3xl font-bold text-indigo-600">{value}</p>
    </div>
  );
}
