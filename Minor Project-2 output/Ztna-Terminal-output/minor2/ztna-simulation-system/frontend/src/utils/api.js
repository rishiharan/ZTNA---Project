import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_BASE_URL || 'http://localhost:5000/api';

const apiClient = axios.create({
    baseURL: API_BASE_URL,
    headers: {
        'Content-Type': 'application/json',
    },
});

// Interceptor to add JWT token to requests
apiClient.interceptors.request.use(config => {
    const token = localStorage.getItem('token');
    if (token) {
        config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
}, error => {
    return Promise.reject(error);
});

// Authentication API calls
export const login = async (credentials) => {
    const response = await apiClient.post('/auth/login', credentials);
    return response.data;
};

export const verifyMFA = async (mfaCode) => {
    const response = await apiClient.post('/auth/verify-mfa', { mfaCode });
    return response.data;
};

// Device API calls
export const getDevices = async () => {
    const response = await apiClient.get('/devices');
    return response.data;
};

export const terminateDevice = async (deviceId) => {
    const response = await apiClient.post(`/devices/terminate`, { deviceId });
    return response.data;
};

// Policy API calls
export const getPolicies = async () => {
    const response = await apiClient.get('/policies');
    return response.data;
};

export const enforcePolicy = async (policyId) => {
    const response = await apiClient.post('/policies/enforce', { policyId });
    return response.data;
};

// Activity log API calls
export const getActivityLogs = async () => {
    const response = await apiClient.get('/logs');
    return response.data;
};

// Topology API call
export const getTopology = async () => {
    const response = await apiClient.get('/topology');
    return response.data;
};