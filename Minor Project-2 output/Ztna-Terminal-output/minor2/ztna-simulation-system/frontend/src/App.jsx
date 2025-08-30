import React from 'react';
import { BrowserRouter as Router, Route, Switch } from 'react-router-dom';
import Dashboard from './components/Dashboard';
import Login from './components/Login';
import MFA from './components/MFA';
import Devices from './pages/Devices';
import Policies from './pages/Policies';
import Topology from './pages/Topology';

const App = () => {
    return (
        <Router>
            <Switch>
                <Route path="/" exact component={Login} />
                <Route path="/mfa" component={MFA} />
                <Route path="/dashboard" component={Dashboard} />
                <Route path="/devices" component={Devices} />
                <Route path="/policies" component={Policies} />
                <Route path="/topology" component={Topology} />
            </Switch>
        </Router>
    );
};

export default App;