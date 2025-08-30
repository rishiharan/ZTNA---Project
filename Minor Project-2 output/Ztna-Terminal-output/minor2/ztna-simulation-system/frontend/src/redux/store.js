import { configureStore } from '@reduxjs/toolkit';
import authReducer from './slices/authSlice';
import devicesReducer from './slices/devicesSlice';
import policiesReducer from './slices/policiesSlice';

const store = configureStore({
  reducer: {
    auth: authReducer,
    devices: devicesReducer,
    policies: policiesReducer,
  },
});

export default store;