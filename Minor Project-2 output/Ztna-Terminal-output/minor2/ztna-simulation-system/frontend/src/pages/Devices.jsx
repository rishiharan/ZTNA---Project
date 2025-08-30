import React, { useEffect } from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { fetchDevices, terminateDevice } from '../redux/slices/devicesSlice';

const Devices = () => {
    const dispatch = useDispatch();
    const devices = useSelector((state) => state.devices.devices);
    const loading = useSelector((state) => state.devices.loading);
    const error = useSelector((state) => state.devices.error);

    useEffect(() => {
        dispatch(fetchDevices());
    }, [dispatch]);

    const handleTerminate = (deviceId) => {
        dispatch(terminateDevice(deviceId));
    };

    if (loading) {
        return <div>Loading devices...</div>;
    }

    if (error) {
        return <div>Error loading devices: {error}</div>;
    }

    return (
        <div>
            <h1>Devices</h1>
            <ul>
                {devices.map((device) => (
                    <li key={device.id}>
                        {device.name} - {device.status}
                        <button onClick={() => handleTerminate(device.id)}>Terminate</button>
                    </li>
                ))}
            </ul>
        </div>
    );
};

export default Devices;