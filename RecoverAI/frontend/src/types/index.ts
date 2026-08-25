export interface Transaction {
  transaction_id: string;
  customer_id: string;
  amount: number;
  status: 'PENDING' | 'FAILED' | 'RECOVERED' | 'SUCCESSFUL';
  payment_method: string;
  failure_reason: string;
  retry_count: number;
  risk_score: number;
  customer_name?: string;
  customer_email?: string;
  customer_phone?: string;
  created_at: string;
  updated_at: string;
}

export interface Customer {
  customer_id: string;
  name: string;
  email: string;
  phone: string;
  risk_level: 'LOW' | 'MEDIUM' | 'HIGH';
  total_transactions: number;
  successful_payments: number;
  failed_payments: number;
  total_spent: number;
  created_at: string;
  updated_at: string;
}

export interface Diagnosis {
  diagnosis: string;
  confidence: number;
  explanation: string;
  supporting_factors: string[];
}

export interface RiskAnalysis {
  risk_score: number;
  risk_level: 'LOW' | 'MEDIUM' | 'HIGH';
  contributing_factors: string[];
}

export interface AgentAnalysis {
  transaction_id: string;
  customer_id: string;
  customer_name: string;
  amount: number;
  failure_reason: string;
  diagnosis: string;
  confidence: number;
  explanation: string;
  supporting_factors: string[];
  risk_score: number;
  risk_level: 'LOW' | 'MEDIUM' | 'HIGH';
  contributing_risk_factors: string[];
  recommended_action: string;
}

export interface RecoveryCase {
  case_id: string;
  transaction_id: string;
  customer_id: string;
  customer_name?: string;
  amount?: number;
  failure_reason?: string;
  risk_score?: number;
  status: 'OPEN' | 'IN_PROGRESS' | 'RECOVERED' | 'ESCALATED' | 'FAILED';
  current_strategy: string;
  recovered_amount: number;
  created_at: string;
  updated_at: string;
}

export interface AuditLog {
  log_id: string;
  transaction_id: string;
  customer_id: string;
  agent: string;
  diagnosis: string;
  decision: string;
  action: string;
  result: string;
  amount: number;
  reason: string;
  timestamp: string;
}

export interface DashboardStats {
  summary: {
    total_transactions: number;
    failed_volume: number;
    recovered_volume: number;
    recovery_rate_percentage: number;
    active_recovery_cases: number;
  };
  failure_reasons: Array<{
    failure_reason: string;
    count: number;
    total_amount: number;
  }>;
  monthly_trend: Array<{
    month: string;
    failed_count: number;
    recovered_count: number;
    recovered_amount: number;
  }>;
  risk_distribution: Array<{
    risk_level: 'LOW' | 'MEDIUM' | 'HIGH';
    count: number;
  }>;
}

export interface ApiResponse<T> {
  success: boolean;
  message?: string;
  data: T;
  meta?: {
    page: number;
    limit: number;
    total: number;
    total_pages: number;
  };
}