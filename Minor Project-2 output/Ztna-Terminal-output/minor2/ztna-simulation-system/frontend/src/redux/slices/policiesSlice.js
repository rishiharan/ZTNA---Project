import { createSlice, createAsyncThunk } from '@reduxjs/toolkit';
import api from '../../utils/api';

export const fetchPolicies = createAsyncThunk('policies/fetchPolicies', async () => {
    const response = await api.get('/api/policies');
    return response.data;
});

export const createPolicy = createAsyncThunk('policies/createPolicy', async (policyData) => {
    const response = await api.post('/api/policies', policyData);
    return response.data;
});

export const enforcePolicy = createAsyncThunk('policies/enforcePolicy', async (policyId) => {
    const response = await api.post(`/api/policies/enforce`, { id: policyId });
    return response.data;
});

const policiesSlice = createSlice({
    name: 'policies',
    initialState: {
        policies: [],
        loading: false,
        error: null,
    },
    reducers: {
        clearPolicies: (state) => {
            state.policies = [];
        },
    },
    extraReducers: (builder) => {
        builder
            .addCase(fetchPolicies.pending, (state) => {
                state.loading = true;
            })
            .addCase(fetchPolicies.fulfilled, (state, action) => {
                state.loading = false;
                state.policies = action.payload;
            })
            .addCase(fetchPolicies.rejected, (state, action) => {
                state.loading = false;
                state.error = action.error.message;
            })
            .addCase(createPolicy.fulfilled, (state, action) => {
                state.policies.push(action.payload);
            })
            .addCase(enforcePolicy.fulfilled, (state, action) => {
                // Handle enforcement logic if needed
            });
    },
});

export const { clearPolicies } = policiesSlice.actions;

export default policiesSlice.reducer;