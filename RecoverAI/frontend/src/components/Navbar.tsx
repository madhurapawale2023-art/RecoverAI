import React from 'react';
import { Bell, Sparkles } from 'lucide-react';

interface NavbarProps {
  activeTab: string;
  onRunDemo: () => void;
}

export const Navbar: React.FC<NavbarProps> = ({ activeTab, onRunDemo }) => {
  const titles: Record<string, string> = {
    dashboard: 'Executive Dashboard',
    transactions: 'Transaction Intelligence',
    recovery: 'Autonomous Recovery Engine',
    agent: 'AI Diagnostic & Agent Reasoning',
    customers: 'Customer Risk Management',
  };

  return (
    <header className="h-16 bg-[#131924]/80 backdrop-blur-md border-b border-[#1E293B] px-6 flex items-center justify-between sticky top-0 z-10">
      <div>
        <h2 className="text-lg font-bold text-white capitalize">{titles[activeTab] || 'RecoverAI'}</h2>
        <p className="text-xs text-slate-400">Real-time financial failure detection & AI recovery</p>
      </div>

      <div className="flex items-center gap-4">
        <button
          onClick={onRunDemo}
          className="flex items-center gap-2 bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-500 hover:to-indigo-500 text-white text-xs font-semibold px-4 py-2 rounded-lg transition-all shadow-md shadow-blue-600/20"
        >
          <Sparkles className="w-4 h-4" />
          <span>Run AI Agent Demo</span>
        </button>

        <div className="relative bg-[#1C2536] p-2 rounded-lg border border-[#1E293B] text-slate-300 hover:text-white cursor-pointer">
          <Bell className="w-5 h-5" />
          <span className="absolute -top-1 -right-1 w-2.5 h-2.5 bg-blue-500 rounded-full border-2 border-[#131924]"></span>
        </div>
      </div>
    </header>
  );
};