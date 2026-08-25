import React, { useState } from 'react';
import { runAgentDemo } from '../services/api';
import { Bot, Sparkles, CheckCircle, AlertTriangle, ArrowRight } from 'lucide-react';

export const AgentDemo: React.FC = () => {
  const [running, setRunning] = useState(false);
  const [result, setResult] = useState<any>(null);

  const executeDemo = async () => {
    try {
      setRunning(true);
      setResult(null);
      const data = await runAgentDemo();
      setResult(data);
    } catch (err) {
      console.error('Error running agent demo:', err);
    } finally {
      setRunning(false);
    }
  };

  return (
    <div className="p-6 space-y-6">
      <div className="bg-[#131924] rounded-xl border border-[#1E293B] p-6 flex flex-col md:flex-row items-center justify-between gap-6">
        <div className="space-y-2">
          <div className="flex items-center gap-2 text-blue-400 font-semibold text-sm">
            <Bot className="w-5 h-5" />
            <span>Autonomous Decision Engine</span>
          </div>
          <h2 className="text-xl font-bold text-white">Live AI Agent Recovery Workflow</h2>
          <p className="text-sm text-slate-400 max-w-xl">
            Triggers end-to-end failure diagnosis, customer risk profiling, strategy selection, and automated database recovery simulation.
          </p>
        </div>

        <button
          onClick={executeDemo}
          disabled={running}
          className="flex items-center gap-2 bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-500 hover:to-indigo-500 text-white font-semibold px-6 py-3 rounded-xl transition-all shadow-lg shadow-blue-600/30 disabled:opacity-50 shrink-0"
        >
          <Sparkles className={`w-5 h-5 ${running ? 'animate-spin' : ''}`} />
          <span>{running ? 'Agent Analyzing...' : 'Trigger Recovery Simulation'}</span>
        </button>
      </div>

      {result && (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {/* Analysis Results */}
          <div className="bg-[#131924] rounded-xl border border-[#1E293B] p-5 space-y-4">
            <h3 className="text-sm font-bold text-white uppercase tracking-wider flex items-center gap-2">
              <AlertTriangle className="w-4 h-4 text-amber-500" />
              1. Diagnostic Intelligence
            </h3>
            <div className="space-y-2 text-sm">
              <p><span className="text-slate-400">Transaction ID:</span> <span className="font-mono text-blue-400">{result.analysis.transaction_id}</span></p>
              <p><span className="text-slate-400">Diagnosis:</span> <span className="text-white font-medium">{result.analysis.diagnosis}</span></p>
              <p><span className="text-slate-400">Confidence Score:</span> <span className="text-emerald-400 font-semibold">{result.analysis.confidence * 100}%</span></p>
              <p><span className="text-slate-400">Risk Score:</span> <span className="text-rose-400 font-semibold">{result.analysis.risk_score} ({result.analysis.risk_level})</span></p>
            </div>
          </div>

          {/* Execution Results */}
          <div className="bg-[#131924] rounded-xl border border-[#1E293B] p-5 space-y-4">
            <h3 className="text-sm font-bold text-white uppercase tracking-wider flex items-center gap-2">
              <CheckCircle className="w-4 h-4 text-emerald-500" />
              2. Executed Recovery Action
            </h3>
            <div className="space-y-2 text-sm">
              <p><span className="text-slate-400">Action Taken:</span> <span className="text-blue-400 font-bold">{result.execution.action_taken}</span></p>
              <p><span className="text-slate-400">New Status:</span> <span className="text-emerald-400 font-bold">{result.execution.new_status}</span></p>
              <p><span className="text-slate-400">Recovered Amount:</span> <span className="text-white font-bold">₹{result.execution.recovered_amount}</span></p>
              <p className="text-xs text-slate-400 mt-2 italic bg-[#0B0F17] p-3 rounded-lg border border-[#1E293B]">
                "{result.execution.result_message}"
              </p>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
