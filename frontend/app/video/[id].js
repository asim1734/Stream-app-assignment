import React, { useEffect, useState } from 'react';
import { View, ActivityIndicator, StyleSheet, Text } from 'react-native';
import { useLocalSearchParams } from 'expo-router';
import { WebView } from 'react-native-webview';
import { getVideoToken } from '../../services/api';
import { StatusBar } from 'expo-status-bar';

export default function VideoPlayer() {
  const { id } = useLocalSearchParams();
  const [streamUrl, setStreamUrl] = useState(null);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchStreamUrl();
  }, [id]);

  const fetchStreamUrl = async () => {
    try {
      // 1. Get the "Permission Slip" (Token) from backend
      const data = await getVideoToken(id);
      
      // 2. Set the URL (e.g., http://.../stream?token=xyz)
      setStreamUrl(data.stream_url);
    } catch (err) {
      setError("Unauthorized or Expired Token");
    }
  };

  if (error) return <View style={styles.center}><Text>{error}</Text></View>;
  
  if (!streamUrl) return <ActivityIndicator size="large" style={styles.center} />;

  return (
    <View style={styles.container}>
      <StatusBar hidden />
      <WebView 
        source={{ uri: streamUrl }} 
        style={styles.webview}
        javaScriptEnabled={true}
        domStorageEnabled={true}
        allowsFullscreenVideo={true}
      />
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: 'black' },
  center: { flex: 1, justifyContent: 'center', alignItems: 'center' },
  webview: { flex: 1 },
});