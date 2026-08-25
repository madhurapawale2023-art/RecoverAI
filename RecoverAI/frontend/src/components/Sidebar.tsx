import React from 'react';
import { 
  LayoutDashboard, 
  ArrowLeftRight, 
  RotateCcw, 
  Bot, 
  Users, 
  ShieldCheck 
} from 'lucide-react';

interface SidebarProps {
  activeTab: string;
  setActiveTab: (tab: string) => void;
}

export const Sidebar: React.FC<SidebarProps> = ({ activeTab, setActiveTab }) => {
  const menuItems = [
    { id: 'dashboard', label: 'Dashboard', icon: LayoutDashboard },
    { id: 'transactions', label: 'Transactions', icon: ArrowLeftRight },
    { id: 'recovery', label: 'Recovery Center', icon: RotateCcw },
    { id: 'agent', label: 'AI Agent Demo', icon: Bot },
    { id: 'customers', label: 'Customers', icon: Users },
  ];

  return (
    <aside className="w-64 bg-[#131924] border-r border-[#1E293B] min-h-screen flex flex-col justify-between p-4">
      <div>
        <div className="flex items-center gap-3 px-3 py-4 mb-6 border-b border-[#1E293B]">
          <div className="bg-blue-600 text-white p-2 rounded-xl flex items-center justify-center">
            <ShieldCheck className="w-6 h-6" />
          </div>
          <div>
            <h1 className="font-bold text-lg text-white tracking-wide">RecoverAI</h1>
            <p className="text-xs text-slate-400">Payment Recovery Platform</p>
          </div>
        </div>

        <nav className="space-y-1">
          {menuItems.map((item) => {
            const Icon = item.icon;
            const isActive = activeTab === item.id;
            return (
              <button
                key={item.id}
                onClick={() => setActiveTab(item.id)}
                className={`w-full flex items-center gap-3 px-4 py-3 rounded-lg text-sm font-medium transition-all ${
                  isActive
                    ? 'bg-blue-600 text-white shadow-lg shadow-blue-600/25'
                    : 'text-slate-400 hover:text-slate-200 hover:bg-[#1C2536]'
                }`}
              >
                <Icon className="w-5 h-5" />
                <span>{item.label}</span>
              </button>
            );
          })}
        </nav>
      </div>

      <div className="bg-[#0B0F17] p-3 rounded-lg border border-[#1E293B]">
        <div className="flex items-center gap-2 mb-1">
          <span className="w-2 h-2 rounded-full bg-emerald-500 animate-pulse"></span>
          <span className="text-xs font-semibold text-emerald-400">System Live</span>
        </div>
        <p className="text-[11px] text-slate-500">Flask Backend: Connected</p>
      </div>
    </aside>
  );
};