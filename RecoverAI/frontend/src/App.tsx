import React, { useState } from 'react';
import { Sidebar } from './components/Sidebar';
import { Navbar } from './components/Navbar';
import { Dashboard } from './pages/Dashboard';
import { Transactions } from './pages/Transactions';
import { Recovery } from './pages/Recovery';
import { AgentDemo } from './pages/AgentDemo';

export const App: React.FC = () => {
  const [activeTab, setActiveTab] = useState('dashboard');

  const handleRunDemo = () => {
    setActiveTab('agent');
  };

  return (
    <div className="flex min-h-screen bg-[#0B0F17] text-slate-100">
      <Sidebar activeTab={activeTab} setActiveTab={setActiveTab} />
      <div className="flex-1 flex flex-col min-w-0">
        <Navbar activeTab={activeTab} onRunDemo={handleRunDemo} />
        <main className="flex-1 overflow-y-auto">
          {activeTab === 'dashboard' && <Dashboard />}
          {activeTab === 'transactions' && <Transactions />}
          {activeTab === 'recovery' && <Recovery />}
          {activeTab === 'agent' && <AgentDemo />}
          {activeTab === 'customers' && <div className="p-6 text-slate-400">Customers View Coming Soon</div>}
        </main>
      </div>
    </div>
  );
};

export default App;