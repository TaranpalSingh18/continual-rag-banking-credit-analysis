import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || '/api';

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000,
});

export const creditAnalysisService = {
  analyzeCredit: async (query, customerId) => {
    try {
      const response = await apiClient.post('/analyze-credit', {
        query,
        customer_id: customerId,
        domain: 'credit'
      });
      return response.data;
    } catch (error) {
      console.error('Credit analysis error:', error);
      throw error;
    }
  },

  ingestDocuments: async (documents, sourceType) => {
    try {
      const response = await apiClient.post('/ingest', {
        documents,
        source_type: sourceType
      });
      return response.data;
    } catch (error) {
      console.error('Document ingestion error:', error);
      throw error;
    }
  },

  recallMemory: async (query) => {
    try {
      const response = await apiClient.get('/memory/recall', {
        params: { query }
      });
      return response.data;
    } catch (error) {
      console.error('Memory recall error:', error);
      throw error;
    }
  },

  checkRetention: async () => {
    try {
      const response = await apiClient.get('/evaluate/retention');
      return response.data;
    } catch (error) {
      console.error('Retention check error:', error);
      throw error;
    }
  },

  checkDrift: async () => {
    try {
      const response = await apiClient.get('/evaluate/drift');
      return response.data;
    } catch (error) {
      console.error('Drift check error:', error);
      throw error;
    }
  }
};

export default apiClient;
