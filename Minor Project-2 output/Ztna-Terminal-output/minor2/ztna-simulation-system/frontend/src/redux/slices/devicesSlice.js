import { createSlice, createAsyncThunk } from '@reduxjs/toolkit';
import api from '../../utils/api';

export const fetchDevices = createAsyncThunk('devices/fetchDevices', async () => {
    const response = await api.get('/api/devices');
    return response.data;
});

export const terminateDevice = createAsyncThunk('devices/terminateDevice', async (deviceId) => {
    const response = await api.post(`/api/devices/terminate`, { id: deviceId });
    return response.data;
});

const devicesSlice = createSlice({
    name: 'devices',
    initialState: {
        devices: [],
        loading: false,
        error: null,
    },
    reducers: {},
    extraReducers: (builder) => {
        builder
            .addCase(fetchDevices.pending, (state) => {
                state.loading = true;
            })
            .addCase(fetchDevices.fulfilled, (state, action) => {
                state.loading = false;
                state.devices = action.payload;
            })
            .addCase(fetchDevices.rejected, (state, action) => {
                state.loading = false;
                state.error = action.error.message;
            })
            .addCase(terminateDevice.fulfilled, (state, action) => {
                state.devices = state.devices.filter(device => device.id !== action.payload.id);
            });
    },
});

export default devicesSlice.reducer;