import React, { useState } from 'react';
import { useDispatch } from 'react-redux';
import { verifyMFA } from '../redux/slices/authSlice';

const MFA = () => {
    const [code, setCode] = useState('');
    const [error, setError] = useState('');
    const dispatch = useDispatch();

    const handleSubmit = (e) => {
        e.preventDefault();
        dispatch(verifyMFA(code))
            .unwrap()
            .then(() => {
                // Handle successful MFA verification
            })
            .catch((err) => {
                setError('Invalid MFA code. Please try again.');
            });
    };

    return (
        <div className="mfa-container">
            <h2>Multi-Factor Authentication</h2>
            <form onSubmit={handleSubmit}>
                <div>
                    <label htmlFor="mfa-code">Enter MFA Code:</label>
                    <input
                        type="text"
                        id="mfa-code"
                        value={code}
                        onChange={(e) => setCode(e.target.value)}
                        required
                    />
                </div>
                {error && <p className="error">{error}</p>}
                <button type="submit">Verify</button>
            </form>
        </div>
    );
};

export default MFA;