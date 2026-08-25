import React, { useEffect, useState } from 'react';
import { getRecoveryCases, simulateRecovery } from '../services/api';
import { RecoveryCase } from '../types';
import { Play, RotateCcw } from 'lucide-react';

export const Recovery: React.FC = () => {
  const [cases, setCases] = useState<RecoveryCase[]>([]);
  const [loading, setLoading] = useState(true);
  const [recoveringId, setRecoveringId] = useState<string | null>(null);

  useEffect(() => {
    fetchCases();
  }, []);

  const fetchCases = async () => {
    try {
      setLoading(true);
      const res = await getRecoveryCases();
      setCases(res.data);
    } catch (err) {
      console.error('Error fetching recovery cases:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleSimulate = async (transactionId: string) => {
    try {
      setRecoveringId(transactionId);
      await simulateRecovery(transactionId);
      await fetchCases();
    } catch (err) {
      console.error('Error simulating recovery:', err);
    } finally {
      setRecoveringId(null);
    }
  };

  return (
    <div className="p-6 space-y-6">
      <div className="bg-[#131924] rounded-xl border border-[#1E293B] p-5">
        <h3 className="text-base font-semibold text-white mb-2">Autonomous Recovery Queue</h3>
        <p className="text-xs text-slate-400">View active recovery cases and manually trigger recovery workflows.</p>
      </div>

      <div className="bg-[#131924] rounded-xl border border-[#1E293B] overflow-hidden">
        {loading ? (
          <div className="p-8 text-center text-slate-400">Loading cases...</div>
        ) : (
          <table className="w-full text-left text-sm text-slate-300">
            <thead className="bg-[#0B0F17] text-slate-400 text-xs uppercase border-b border-[#1E293B]">
              <tr>
                <th className="px-6 py-3">Case ID</th>
                <th className="px-6 py-3">Transaction ID</th>
                <th className="px-6 py-3">Strategy</th>
                <th className="px-6 py-3">Status</th>
                <th className="px-6 py-3">Action</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-[#1E293B]">
              {cases.map((item) => (
                <tr key={item.case_id} className="hover:bg-[#1C2536]/50">
                  <td className="px-6 py-4 font-mono text-xs text-slate-300">{item.case_id}</td>
                  <td className="px-6 py-4 font-mono text-xs text-blue-400">{item.transaction_id}</td>
                  <td className="px-6 py-4">{item.current_strategy}</td>
                  <td className="px-6 py-4">
                    <span className="px-2.5 py-1 rounded-full text-[11px] font-semibold bg-blue-500/10 text-blue-400 border border-blue-500/20">
                      {item.status}
                    </span>
                  </td>
                  <td className="px-6 py-4">
                    <button
                      disabled={recoveringId === item.transaction_id}
                      onClick={() => handleSimulate(item.transaction_id)}
                      className="flex items-center gap-1.5 text-xs bg-blue-600 hover:bg-blue-500 text-white px-3 py-1.5 rounded-lg font-medium transition-all disabled:opacity-50"
                    >
                      {recoveringId === item.transaction_id ? (
                        <RotateCcw className="w-3.5 h-3.5 animate-spin" />
                      ) : (
                        <Play className="w-3.5 h-3.5" />
                      )}
                      <span>Simulate</span>
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </div>
    </div>
  );
};