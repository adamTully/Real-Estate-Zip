import React, { useState, useEffect } from 'react';
import { Instagram, ExternalLink, CheckCircle2, AlertCircle, Loader2 } from 'lucide-react';
import axios from 'axios';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || 'http://localhost:8001';
const API = `${BACKEND_URL}/api`;

// Simple UI components
const Card = ({ children, className = "" }) => (
  <div className={`bg-white rounded-lg border border-neutral-200 shadow-sm ${className}`}>
    {children}
  </div>
);

const Button = ({ children, onClick, disabled, variant = "default", size = "default", className = "" }) => {
  const baseClasses = "inline-flex items-center justify-center rounded-md font-medium transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 disabled:opacity-50 disabled:pointer-events-none";
  const variantClasses = {
    default: "bg-primary text-primary-foreground hover:bg-primary/90 bg-blue-600 text-white hover:bg-blue-700",
    outline: "border border-input hover:bg-accent hover:text-accent-foreground border-neutral-300 hover:bg-neutral-50",
    ghost: "hover:bg-accent hover:text-accent-foreground hover:bg-neutral-100",
    destructive: "bg-red-600 text-white hover:bg-red-700"
  };
  const sizeClasses = {
    default: "h-10 py-2 px-4",
    sm: "h-8 px-3 text-sm"
  };
  
  return (
    <button 
      onClick={onClick}
      disabled={disabled}
      className={`${baseClasses} ${variantClasses[variant]} ${sizeClasses[size]} ${className}`}
    >
      {children}
    </button>
  );
};

const Alert = ({ children, variant = "default", className = "" }) => {
  const variantClasses = {
    default: "border-neutral-200 text-neutral-900",
    destructive: "border-red-200 bg-red-50 text-red-900"
  };
  
  return (
    <div className={`relative w-full rounded-lg border p-4 ${variantClasses[variant]} ${className}`}>
      {children}
    </div>
  );
};

const InstagramIntegration = () => {
  const [connectionStatus, setConnectionStatus] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [posting, setPosting] = useState(false);

  // Check connection status on component mount
  useEffect(() => {
    checkConnectionStatus();
    
    // Check for URL parameters (OAuth callback indicators)
    const urlParams = new URLSearchParams(window.location.search);
    if (urlParams.get('instagram_connected') === 'true') {
      setError('');
      checkConnectionStatus();
      // Clean up URL
      window.history.replaceState({}, document.title, window.location.pathname);
    } else if (urlParams.get('instagram_error') === 'true') {
      setError('Failed to connect Instagram account. Please try again.');
      // Clean up URL
      window.history.replaceState({}, document.title, window.location.pathname);
    }
  }, []);

  const checkConnectionStatus = async () => {
    try {
      setLoading(true);
      const token = localStorage.getItem('auth_token');
      
      if (!token) {
        setError('Authentication required');
        return;
      }

      const response = await axios.get(`${API}/instagram/connection`, {
        headers: { Authorization: `Bearer ${token}` }
      });

      setConnectionStatus(response.data);
      setError('');
    } catch (err) {
      console.error('Error checking Instagram connection:', err);
      setError(err.response?.data?.detail || 'Failed to check Instagram connection');
    } finally {
      setLoading(false);
    }
  };

  const connectInstagram = async () => {
    try {
      const token = localStorage.getItem('auth_token');
      
      if (!token) {
        setError('Authentication required');
        return;
      }

      const response = await axios.get(`${API}/instagram/auth-url`, {
        headers: { Authorization: `Bearer ${token}` }
      });

      // Redirect to Instagram OAuth
      window.location.href = response.data.auth_url;
    } catch (err) {
      console.error('Error getting Instagram auth URL:', err);
      setError(err.response?.data?.detail || 'Failed to connect Instagram');
    }
  };

  const disconnectInstagram = async () => {
    try {
      setLoading(true);
      const token = localStorage.getItem('auth_token');
      
      await axios.delete(`${API}/instagram/disconnect`, {
        headers: { Authorization: `Bearer ${token}` }
      });

      setConnectionStatus({ connected: false });
      setError('');
    } catch (err) {
      console.error('Error disconnecting Instagram:', err);
      setError(err.response?.data?.detail || 'Failed to disconnect Instagram');
    } finally {
      setLoading(false);
    }
  };

  const postToInstagram = async (content, imageUrl = null) => {
    try {
      setPosting(true);
      const token = localStorage.getItem('auth_token');
      
      if (!token) {
        throw new Error('Authentication required');
      }

      const response = await axios.post(`${API}/instagram/post`, {
        content: content,
        image_url: imageUrl
      }, {
        headers: { Authorization: `Bearer ${token}` }
      });

      if (response.data.success) {
        return {
          success: true,
          message: 'Posted successfully to Instagram!',
          permalink: response.data.permalink
        };
      } else {
        throw new Error(response.data.error || 'Failed to post to Instagram');
      }
    } catch (err) {
      console.error('Error posting to Instagram:', err);
      return {
        success: false,
        error: err.response?.data?.error || err.message || 'Failed to post to Instagram'
      };
    } finally {
      setPosting(false);
    }
  };

  if (loading) {
    return (
      <Card className="p-4">
        <div className="flex items-center gap-2">
          <Loader2 className="w-4 h-4 animate-spin" />
          <span className="text-sm text-neutral-600">Checking Instagram connection...</span>
        </div>
      </Card>
    );
  }

  return (
    <div className="space-y-4">
      <Card className="p-4">
        <div className="flex items-center justify-between">
          <div className="flex items-center gap-3">
            <Instagram className="w-5 h-5 text-pink-500" />
            <div>
              <h3 className="font-medium text-neutral-900">Instagram Connection</h3>
              {connectionStatus?.connected ? (
                <div className="flex items-center gap-2 text-sm text-green-600">
                  <CheckCircle2 className="w-4 h-4" />
                  <span>Connected as @{connectionStatus.username}</span>
                </div>
              ) : (
                <p className="text-sm text-neutral-500">Connect your Instagram account to post directly</p>
              )}
            </div>
          </div>
          
          <div className="flex gap-2">
            {connectionStatus?.connected ? (
              <Button
                variant="destructive"
                size="sm"
                onClick={disconnectInstagram}
                disabled={loading}
              >
                Disconnect
              </Button>
            ) : (
              <Button
                variant="default"
                size="sm"
                onClick={connectInstagram}
                className="bg-pink-500 hover:bg-pink-600"
              >
                <Instagram className="w-4 h-4 mr-2" />
                Connect Instagram
              </Button>
            )}
          </div>
        </div>
        
        {connectionStatus?.connected && (
          <div className="mt-3 pt-3 border-t border-neutral-200">
            <div className="text-xs text-neutral-500 space-y-1">
              <div>Account Type: {connectionStatus.account_type}</div>
              <div>Connected: {new Date(connectionStatus.connected_at).toLocaleDateString()}</div>
            </div>
          </div>
        )}
      </Card>

      {error && (
        <Alert variant="destructive">
          <AlertCircle className="w-4 h-4 mr-2 inline" />
          {error}
        </Alert>
      )}
    </div>
  );
};

// Export both the component and the posting function for use in other components
export default InstagramIntegration;
export { InstagramIntegration };