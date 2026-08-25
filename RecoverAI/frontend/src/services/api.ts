import axios from 'axios';
import { 
  ApiResponse, 
  DashboardStats, 
  Transaction, 
  RecoveryCase, 
  AuditLog, 
  AgentAnalysis, 
  Customer 
} from '../types';

const API_BASE_URL = '/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const getDashboardStats = async (): Promise<DashboardStats> => {
  const response = await api.get<ApiResponse<DashboardStats>>('/dashboard/stats');
  return response.data.data || (response.data as unknown as DashboardStats);
};

export const getTransactions = async (
  page = 1,
  limit = 20,
  status?: string,
  search?: string,
  failure_reason?: string
) => {
  const params = new URLSearchParams({ page: page.toString(), limit: limit.toString() });
  if (status) params.append('status', status);
  if (search) params.append('search', search);
  if (failure_reason) params.append('failure_reason', failure_reason);

  const response = await api.get<ApiResponse<Transaction[]>>(`/transactions?${params.toString()}`);
  return response.data;
};

export const getTransactionDetail = async (transactionId: string) => {
  const response = await api.get<ApiResponse<any>>(`/transactions/${transactionId}`);
  return response.data.data || response.data;
};

export const simulateRecovery = async (transactionId: string) => {
  const response = await api.post<ApiResponse<any>>(`/recovery/simulate/${transactionId}`);
  return response.data.data || response.data;
};

export const getRecoveryCases = async (page = 1, limit = 20, status?: string) => {
  const params = new URLSearchParams({ page: page.toString(), limit: limit.toString() });
  if (status) params.append('status', status);

  const response = await api.get<ApiResponse<RecoveryCase[]>>(`/recovery/cases?${params.toString()}`);
  return response.data;
};

export const getAuditLogs = async (limit = 50): Promise<AuditLog[]> => {
  const response = await api.get<ApiResponse<AuditLog[]>>(`/recovery/logs?limit=${limit}`);
  return response.data.data || (response.data as unknown as AuditLog[]);
};

export const analyzeTransaction = async (transactionId: string): Promise<AgentAnalysis> => {
  const response = await api.post<ApiResponse<AgentAnalysis>>(`/agent/analyze/${transactionId}`);
  return response.data.data || (response.data as unknown as AgentAnalysis);
};

// 🟢 Corrected: Direct Fallback to ensure Demo data is never undefined
export const runAgentDemo = async () => {
  const response = await api.post<ApiResponse<any>>('/agent/demo');
  return response.data.data || response.data;
};

export const getCustomers = async (page = 1, limit = 20, search?: string, risk_level?: string) => {
  const params = new URLSearchParams({ page: page.toString(), limit: limit.toString() });
  if (search) params.append('search', search);
  if (risk_level) params.append('risk_level', risk_level);

  const response = await api.get<ApiResponse<Customer[]>>(`/customers?${params.toString()}`);
  return response.data;
};

export const getCustomerDetail = async (customerId: string) => {
  const response = await api.get<ApiResponse<any>>(`/customers/${customerId}`);
  return response.data.data || response.data;
};

export default api;