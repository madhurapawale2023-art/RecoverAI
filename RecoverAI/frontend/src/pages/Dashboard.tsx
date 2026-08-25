import React, { useEffect, useState } from 'react';
import { getDashboardStats } from '../services/api';
import { DashboardStats } from '../types';
import { IndianRupee, TrendingUp, AlertTriangle, RefreshCw } from 'lucide-react';
import { 
  BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, 
  PieChart, Pie, Cell 
} from 'recharts';

export const Dashboard: React.FC = () => {
  const [stats, setStats] = useState<DashboardStats | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchStats();
  }, []);

  const fetchStats = async () => {
    try {
      setLoading(true);
      const data = await getDashboardStats();
      setStats(data);
    } catch (err) {
      console.error("Error fetching dashboard stats:", err);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return <div className="p-8 text-slate-400">Loading dashboard metrics...</div>;
  }

  const COLORS = ['#3B82F6', '#EF4444', '#F59E0B', '#10B981', '#8B5CF6'];

  return (
    <div className="p-6 space-y-6">
      {/* Metric Cards Grid */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        <div className="bg-[#131924] p-5 rounded-xl border border-[#1E293B]">
          <div className="flex items-center justify-between mb-2">
            <span className="text-slate-400 text-xs font-medium">Total Failed Volume</span>
            <AlertTriangle className="w-4 h-4 text-rose-500" />
          </div>
          <div className="text-2xl font-bold text-white">
            ₹{stats?.summary.failed_volume.toLocaleString('en-IN')}
          </div>
        </div>

        <div className="bg-[#131924] p-5 rounded-xl border border-[#1E293B]">
          <div className="flex items-center justify-between mb-2">
            <span className="text-slate-400 text-xs font-medium">Recovered Volume</span>
            <IndianRupee className="w-4 h-4 text-emerald-500" />
          </div>
          <div className="text-2xl font-bold text-emerald-400">
            ₹{stats?.summary.recovered_volume.toLocaleString('en-IN')}
          </div>
        </div>

        <div className="bg-[#131924] p-5 rounded-xl border border-[#1E293B]">
          <div className="flex items-center justify-between mb-2">
            <span className="text-slate-400 text-xs font-medium">Recovery Rate</span>
            <TrendingUp className="w-4 h-4 text-blue-500" />
          </div>
          <div className="text-2xl font-bold text-blue-400">
            {stats?.summary.recovery_rate_percentage}%
          </div>
        </div>

        <div className="bg-[#131924] p-5 rounded-xl border border-[#1E293B]">
          <div className="flex items-center justify-between mb-2">
            <span className="text-slate-400 text-xs font-medium">Active Recovery Cases</span>
            <RefreshCw className="w-4 h-4 text-amber-500 animate-spin" />
          </div>
          <div className="text-2xl font-bold text-amber-400">
            {stats?.summary.active_recovery_cases}
          </div>
        </div>
      </div>

      {/* Charts Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Failure Reasons Chart */}
        <div className="bg-[#131924] p-5 rounded-xl border border-[#1E293B]">
          <h3 className="text-sm font-semibold text-white mb-4">Failure Reasons Distribution</h3>
          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={stats?.failure_reasons}>
                <XAxis dataKey="failure_reason" stroke="#64748B" fontSize={12} />
                <YAxis stroke="#64748B" fontSize={12} />
                <Tooltip contentStyle={{ backgroundColor: '#0B0F17', borderColor: '#1E293B', color: '#fff' }} />
                <Bar dataKey="count" fill="#3B82F6" radius={[4, 4, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Risk Distribution Chart */}
        <div className="bg-[#131924] p-5 rounded-xl border border-[#1E293B]">
          <h3 className="text-sm font-semibold text-white mb-4">Customer Risk Level Breakdown</h3>
          <div className="h-64 flex items-center justify-center">
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie
                  data={stats?.risk_distribution}
                  dataKey="count"
                  nameKey="risk_level"
                  cx="50%"
                  cy="50%"
                  outerRadius={80}
                  label
                >
                  {stats?.risk_distribution.map((_, index) => (
                    <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                  ))}
                </Pie>
                <Tooltip contentStyle={{ backgroundColor: '#0B0F17', borderColor: '#1E293B', color: '#fff' }} />
              </PieChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>
    </div>
  );
};