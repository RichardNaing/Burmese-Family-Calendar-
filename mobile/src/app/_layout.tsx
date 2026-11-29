import { useFonts } from 'expo-font';
import { Stack } from 'expo-router/stack';
import { StatusBar } from 'expo-status-bar';
import { ActivityIndicator, View } from 'react-native';
import { SafeAreaProvider } from 'react-native-safe-area-context';
import { SettingsProvider, useSettings } from '../lib/settings';
import { C } from '../lib/theme';

export default function RootLayout() {
  const [fontsLoaded] = useFonts({
    // bundled from assets/fonts so web exports never reference node_modules paths
    NotoSansMyanmar_400Regular: require('../../assets/fonts/NotoSansMyanmar_400Regular.ttf'),
    NotoSansMyanmar_700Bold: require('../../assets/fonts/NotoSansMyanmar_700Bold.ttf'),
    MartianMono_300Light: require('../../assets/fonts/MartianMono_300Light.ttf'),
    MartianMono_400Regular: require('../../assets/fonts/MartianMono_400Regular.ttf'),
    MartianMono_500Medium: require('../../assets/fonts/MartianMono_500Medium.ttf'),
    MartianMono_700Bold: require('../../assets/fonts/MartianMono_700Bold.ttf'),
  });
  return (
    <SafeAreaProvider>
      <SettingsProvider>
        <StatusBar style="dark" />
        {fontsLoaded ? <Root /> : <Loading />}
      </SettingsProvider>
    </SafeAreaProvider>
  );
}

function Root() {
  const { ready } = useSettings();
  if (!ready) return <Loading />;
  return (
    <Stack screenOptions={{ headerShown: false, contentStyle: { backgroundColor: C.backdrop } }}>
      <Stack.Screen name="(tabs)" />
      <Stack.Screen name="day/[date]" options={{ presentation: 'modal' }} />
    </Stack>
  );
}

function Loading() {
  return (
    <View style={{ flex: 1, backgroundColor: C.backdrop, alignItems: 'center', justifyContent: 'center' }}>
      <ActivityIndicator color={C.red} />
    </View>
  );
}
