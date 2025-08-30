import React, { useEffect, useState } from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { fetchDevices } from '../redux/slices/devicesSlice';
import { fetchPolicies } from '../redux/slices/policiesSlice';
import { fetchActivityLogs } from '../redux/slices/activityLogSlice';

const Dashboard = () => {
    const dispatch = useDispatch();
    const devices = useSelector((state) => state.devices.devices);
    const policies = useSelector((state) => state.policies.policies);
    const activityLogs = useSelector((state) => state.activityLog.logs);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        const loadData = async () => {
            await Promise.all([
                dispatch(fetchDevices()),
                dispatch(fetchPolicies()),
                dispatch(fetchActivityLogs()),
            ]);
            setLoading(false);
        };

        loadData();
    }, [dispatch]);

    if (loading) {
        return <div>Loading...</div>;
    }

    return (
        <div className="dashboard">
            <h1>Admin Dashboard</h1>
            <section>
                <h2>Devices</h2>
                <ul>
                    {devices.map((device) => (
                        <li key={device.id}>{device.name}</li>
                    ))}
                </ul>
            </section>
            <section>
                <h2>Policies</h2>
                <ul>
                    {policies.map((policy) => (
                        <li key={policy.id}>{policy.name}</li>
                    ))}
                </ul>
            </section>
            <section>
                <h2>Activity Logs</h2>
                <ul>
                    {activityLogs.map((log) => (
                        <li key={log.id}>{log.message}</li>
                    ))}
                </ul>
            </section>
        </div>
    );
};

export default Dashboard;