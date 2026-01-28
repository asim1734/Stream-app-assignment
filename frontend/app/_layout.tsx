import { Stack } from 'expo-router';

export default function Layout() {
  return (
    <Stack screenOptions={{ headerShown: false }}>
      {/* This automatically loads:
        - index.js (Login)
        - signup.js
        - dashboard.js
        - settings.js
        - video/[id].js
      */}
    </Stack>
  );
}