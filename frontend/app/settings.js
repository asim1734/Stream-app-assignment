import React, { useEffect, useState } from 'react';
import { View, Text, TouchableOpacity, StyleSheet, ActivityIndicator } from 'react-native';
import { useRouter } from 'expo-router';
import api, { logout } from '../services/api';
import { StatusBar } from 'expo-status-bar';

export default function Settings() {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);
  const router = useRouter();

  useEffect(() => {
    fetchUserProfile();
  }, []);

  const fetchUserProfile = async () => {
    try {
      // 1. Fetch user data using the token
      const response = await api.get('/auth/me');
      setUser(response.data);
    } catch (error) {
      console.error("Failed to fetch profile", error);
    } finally {
      setLoading(false);
    }
  };

  const handleLogout = async () => {
    // 2. Clear JWT and navigate back to Login
    await logout();
    router.replace('/'); 
  };

  if (loading) return <ActivityIndicator size="large" style={styles.center} />;

  return (
    <View style={styles.container}>
      <StatusBar style="dark" />
      <Text style={styles.title}>Settings</Text>
      
      {user ? (
        <View style={styles.card}>
          <View style={styles.row}>
            <Text style={styles.label}>Name</Text>
            <Text style={styles.value}>{user.name}</Text>
          </View>
          <View style={styles.divider} />
          <View style={styles.row}>
            <Text style={styles.label}>Email</Text>
            <Text style={styles.value}>{user.email}</Text>
          </View>
        </View>
      ) : (
        <Text style={styles.errorText}>Could not load user data</Text>
      )}

      <TouchableOpacity style={styles.logoutButton} onPress={handleLogout}>
        <Text style={styles.logoutText}>Log Out</Text>
      </TouchableOpacity>

      <TouchableOpacity style={styles.backButton} onPress={() => router.back()}>
        <Text style={styles.backText}>← Back to Dashboard</Text>
      </TouchableOpacity>
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, padding: 20, backgroundColor: '#f0f2f5', paddingTop: 60 },
  center: { flex: 1, justifyContent: 'center', alignItems: 'center' },
  title: { fontSize: 32, fontWeight: 'bold', marginBottom: 30, color: '#333' },
  card: { backgroundColor: 'white', borderRadius: 12, padding: 20, marginBottom: 30, shadowColor: '#000', shadowOpacity: 0.05, shadowRadius: 10, elevation: 2 },
  row: { marginBottom: 15 },
  divider: { height: 1, backgroundColor: '#eee', marginVertical: 10 },
  label: { fontSize: 14, color: '#888', textTransform: 'uppercase', marginBottom: 5 },
  value: { fontSize: 18, fontWeight: '500', color: '#333' },
  errorText: { color: 'red', marginBottom: 20 },
  logoutButton: { backgroundColor: '#ff3b30', padding: 18, borderRadius: 12, alignItems: 'center', marginBottom: 15 },
  logoutText: { color: 'white', fontSize: 18, fontWeight: 'bold' },
  backButton: { padding: 15, alignItems: 'center' },
  backText: { color: '#007AFF', fontSize: 16 },
});