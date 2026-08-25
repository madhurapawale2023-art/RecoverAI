import React, { useEffect, useState } from 'react';
import { getTransactions } from '../services/api';
import { Transaction } from '../types';
import { Search, Filter, RefreshCw } from 'lucide-react';

export const Transactions: React.FC = () => {
  const [transactions, setTransactions] = useState<Transaction[]>([]);
  const [loading, setLoading] = useState(true);
  const [search, setSearch] = useState('');
  const [status, setStatus] = useState('');

  useEffect(() => {
    fetchData();
  }, [status]);

  const fetchData = async () => {
    try {
      setLoading(true);
      const res = await getTransactions(1, 20, status || undefined, search || undefined);
      setTransactions(res.data);
    } catch (err) {
      console.error('Error fetching transactions:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleSearchSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    fetchData();
  };

  return (
    <div className="p-6 space-y-6">
      {/* Search and Filters */}
      <div className="flex flex-col sm:flex-row items-center justify-between gap-4 bg-[#131924] p-4 rounded-xl border border-[#1E293B]">
        <form onSubmit={handleSearchSubmit} className="relative flex-1 w-full">
          <Search className="w-4 h-4 absolute left-3 top-1/2 -translate-y-1/2 text-slate-400" />
          <input
            type="text"
            placeholder="Search by ID or customer..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            className="w-full bg-[#0B0F17] border border-[#1E293B] rounded-lg pl-9 pr-4 py-2 text-sm text-slate-200 placeholder-slate-500 focus:outline-none focus:border-blue-500"
          />
        </form>

        <div className="flex items-center gap-3 w-full sm:w-auto">
          <Filter className="w-4 h-4 text-slate-400" />
          <select
            value={status}
            onChange={(e) => setStatus(e.target.value)}
            className="bg-[#0B0F17] border border-[#1E293B] rounded-lg px-3 py-2 text-sm text-slate-200 focus:outline-none focus:border-blue-500"
          >
            <option value="">All Statuses</option>
            <option value="FAILED">FAILED</option>
            <option value="RECOVERED">RECOVERED</option>
            <option value="PENDING">PENDING</option>
          </select>
          <button
            onClick={fetchData}
            className="p-2 bg-[#1C2536] border border-[#1E293B] rounded-lg text-slate-300 hover:text-white"
          >
            <RefreshCw className="w-4 h-4" />
          </button>
        </div>
      </div>

      {/* Transactions Table */}
      <div className="bg-[#131924] rounded-xl border border-[#1E293B] overflow-hidden">
        {loading ? (
          <div className="p-8 text-center text-slate-400">Loading transactions...</div>
        ) : (
          <table className="w-full text-left text-sm text-slate-300">
            <thead className="bg-[#0B0F17] text-slate-400 text-xs uppercase border-b border-[#1E293B]">
              <tr>
                <th className="px-6 py-3">Transaction ID</th>
                <th className="px-6 py-3">Customer</th>
                <th className="px-6 py-3">Amount</th>
                <th className="px-6 py-3">Status</th>
                <th className="px-6 py-3">Failure Reason</th>
                <th className="px-6 py-3">Risk Score</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-[#1E293B]">
              {transactions.map((tx) => (
                <tr key={tx.transaction_id} className="hover:bg-[#1C2536]/50 transition-colors">
                  <td className="px-6 py-4 font-mono text-xs text-blue-400">{tx.transaction_id}</td>
                  <td className="px-6 py-4">{tx.customer_name || tx.customer_id}</td>
                  <td className="px-6 py-4 font-semibold text-white">₹{tx.amount.toLocaleString('en-IN')}</td>
                  <td className="px-6 py-4">
                    <span
                      className={`px-2.5 py-1 rounded-full text-[11px] font-semibold ${
                        tx.status === 'RECOVERED'
                          ? 'bg-emerald-500/10 text-emerald-400 border border-emerald-500/20'
                          : tx.status === 'FAILED'
                          ? 'bg-rose-500/10 text-rose-400 border border-rose-500/20'
                          : 'bg-amber-500/10 text-amber-400 border border-amber-500/20'
                      }`}
                    >
                      {tx.status}
                    </span>
                  </td>
                  <td className="px-6 py-4 text-slate-400">{tx.failure_reason || '-'}</td>
                  <td className="px-6 py-4 font-medium">{tx.risk_score}</td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </div>
    </div>
  );
};