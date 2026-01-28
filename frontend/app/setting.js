import React, { useEffect, useState } from 'react';
import { View, Text, TouchableOpacity, StyleSheet } from 'react-native';
import { useRouter } from 'expo-router';
import api, { logout } from '../services/api';

export default function Settings() {
  const [user, setUser] = useState(null);
  const router = useRouter();

  useEffect(() => {
    // Fetch user details from /auth/me
    api.get('/auth/me')
      .then(res => setUser(res.data))
      .catch(err => console.error(err));
  }, []);

  const handleLogout = async () => {
    await logout();
    router.replace('/'); // Go back to Login
  };

  return (
    <View style={styles.container}>
      <Text style={styles.title}>Settings</Text>
      
      {user && (
        <View style={styles.infoBox}>
          <Text style={styles.label}>Name:</Text>
          <Text style={styles.value}>{user.name}</Text>
          
          <Text style={styles.label}>Email:</Text>
          <Text style={styles.value}>{user.email}</Text>
        </View>
      )}

      <TouchableOpacity style={styles.logoutButton} onPress={handleLogout}>
        <Text style={styles.logoutText}>Log Out</Text>
      </TouchableOpacity>
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, padding: 20, backgroundColor: '#fff', paddingTop: 60 },
  title: { fontSize: 30, fontWeight: 'bold', marginBottom: 30 },
  infoBox: { marginBottom: 40 },
  label: { fontSize: 16, color: '#666', marginTop: 10 },
  value: { fontSize: 20, fontWeight: '500', color: '#333' },
  logoutButton: { backgroundColor: '#ff3b30', padding: 15, borderRadius: 10, alignItems: 'center' },
  logoutText: { color: 'white', fontSize: 18, fontWeight: 'bold' },
});