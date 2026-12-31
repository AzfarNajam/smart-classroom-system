import React, {useState} from 'react';
import {NavigationContainer} from '@react-navigation/native';
import {createStackNavigator} from '@react-navigation/stack';
import AuthNavigator from './src/AuthNavigator';
import AppNavigator from './src/AppNavigator';
import SignInScreen from './src/Screens/AuthScreens/SignInScreen';

const App = () => {
  const Stack = createStackNavigator();
  const [isLoggedIn, setIsLoggedIn] = useState(false);
  const handleLogin = () => {
    setIsLoggedIn(true);
  };
  return (
    <NavigationContainer>
      {isLoggedIn ? 
      <AuthNavigator >
         
        <SignInScreen handleLogin={handleLogin}/>
        </AuthNavigator> : <AppNavigator />}
    </NavigationContainer>
    //<AuthNavigator />;
  );
};

export default App;
