import React, { useEffect, useState } from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { fetchPolicies, enforcePolicy } from '../redux/slices/policiesSlice';

const Policies = () => {
    const dispatch = useDispatch();
    const policies = useSelector((state) => state.policies.policies);
    const [selectedPolicy, setSelectedPolicy] = useState(null);

    useEffect(() => {
        dispatch(fetchPolicies());
    }, [dispatch]);

    const handleEnforcePolicy = () => {
        if (selectedPolicy) {
            dispatch(enforcePolicy(selectedPolicy));
        }
    };

    return (
        <div className="p-4">
            <h1 className="text-2xl font-bold mb-4">Security Policies</h1>
            <ul className="list-disc pl-5">
                {policies.map((policy) => (
                    <li key={policy.id} className="mb-2">
                        <span>{policy.name}</span>
                        <button
                            className="ml-2 text-blue-500"
                            onClick={() => setSelectedPolicy(policy.id)}
                        >
                            Select
                        </button>
                    </li>
                ))}
            </ul>
            <button
                className="mt-4 bg-blue-500 text-white py-2 px-4 rounded"
                onClick={handleEnforcePolicy}
                disabled={!selectedPolicy}
            >
                Enforce Selected Policy
            </button>
        </div>
    );
};

export default Policies;