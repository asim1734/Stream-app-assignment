import React, { useEffect, useState, useCallback } from 'react';
import { View, Text, FlatList, Image, TouchableOpacity, StyleSheet, ActivityIndicator, RefreshControl, SafeAreaView } from 'react-native';
import { useRouter } from 'expo-router';
import { getDashboard } from '../services/api';
import { StatusBar } from 'expo-status-bar';

export default function Dashboard() {
  const [videos, setVideos] = useState([]);
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false); // For Pull-to-Refresh
  const router = useRouter();

  useEffect(() => {
    loadVideos();
  }, []);

  const loadVideos = async () => {
    try {
      const response = await getDashboard();
      setVideos(response.data);
    } catch (error) {
      console.error("Failed to load videos", error);
    } finally {
      setLoading(false);
      setRefreshing(false);
    }
  };

  // ✅ Pull-to-Refresh Handler
  const onRefresh = useCallback(() => {
    setRefreshing(true);
    loadVideos();
  }, []);

  const renderVideoItem = ({ item }) => (
    <TouchableOpacity 
      style={styles.card} 
      activeOpacity={0.9}
      onPress={() => router.push(`/video/${item.id}`)} 
    >
      <View style={styles.thumbnailContainer}>
        <Image source={{ uri: item.thumbnail_url }} style={styles.thumbnail} resizeMode="cover" />
        {/* Overlay Play Icon */}
        <View style={styles.playOverlay}>
          <Text style={styles.playIcon}>▶</Text>
        </View>
      </View>
      <View style={styles.info}>
        <Text style={styles.videoTitle} numberOfLines={2}>{item.title}</Text>
        <Text style={styles.videoDesc} numberOfLines={2}>{item.description}</Text>
      </View>
    </TouchableOpacity>
  );

  if (loading) return (
    <View style={[styles.container, styles.center]}>
      <ActivityIndicator size="large" color="#E50914" />
    </View>
  );

  return (
    <SafeAreaView style={styles.container}>
      <StatusBar style="light" />
      
      {/* Header */}
      <View style={styles.header}>
        <Text style={styles.headerTitle}>🔥 StreamApp</Text>
        <TouchableOpacity onPress={() => router.push('/settings')}>
          <Text style={styles.settingsLink}>👤</Text>
        </TouchableOpacity>
      </View>

      <FlatList
        data={videos}
        renderItem={renderVideoItem}
        keyExtractor={(item) => item.id}
        contentContainerStyle={styles.list}
        refreshControl={
          <RefreshControl refreshing={refreshing} onRefresh={onRefresh} tintColor="#fff" />
        }
      />
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#121212', paddingTop: 40 }, // Dark Background
  center: { justifyContent: 'center', alignItems: 'center' },
  
  header: { 
    flexDirection: 'row', 
    justifyContent: 'space-between', 
    paddingHorizontal: 20, 
    marginBottom: 20, 
    alignItems: 'center',
    borderBottomWidth: 1,
    borderBottomColor: '#222',
    paddingBottom: 15
  },
  headerTitle: { fontSize: 24, fontWeight: '900', color: '#E50914', letterSpacing: 0.5 }, // Netflix Red
  settingsLink: { fontSize: 24 },

  list: { paddingHorizontal: 15 },
  
  card: { 
    backgroundColor: '#1E1E1E', 
    borderRadius: 12, 
    marginBottom: 25, 
    overflow: 'hidden', 
    borderWidth: 1,
    borderColor: '#333'
  },
  thumbnailContainer: { position: 'relative' },
  thumbnail: { width: '100%', height: 200, opacity: 0.9 },
  
  playOverlay: {
    position: 'absolute',
    top: '50%', left: '50%',
    transform: [{translateX: -25}, {translateY: -25}],
    width: 50, height: 50,
    backgroundColor: 'rgba(0,0,0,0.6)',
    borderRadius: 25,
    justifyContent: 'center',
    alignItems: 'center',
    borderWidth: 2,
    borderColor: '#fff'
  },
  playIcon: { color: 'white', fontSize: 20, marginLeft: 3 },

  info: { padding: 15 },
  videoTitle: { fontSize: 18, fontWeight: 'bold', marginBottom: 6, color: '#fff' },
  videoDesc: { fontSize: 14, color: '#aaa', lineHeight: 20 },
});