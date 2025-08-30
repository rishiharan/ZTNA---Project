import React, { useEffect, useState } from 'react';
import { fetchTopology } from '../utils/api';

const Topology = () => {
    const [topologyData, setTopologyData] = useState(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {
        const getTopologyData = async () => {
            try {
                const data = await fetchTopology();
                setTopologyData(data);
            } catch (err) {
                setError(err.message);
            } finally {
                setLoading(false);
            }
        };

        getTopologyData();
    }, []);

    if (loading) {
        return <div>Loading...</div>;
    }

    if (error) {
        return <div>Error: {error}</div>;
    }

    return (
        <div>
            <h1>Network Topology</h1>
            {/* Visualization logic will go here */}
            <pre>{JSON.stringify(topologyData, null, 2)}</pre>
        </div>
    );
};

export default Topology;