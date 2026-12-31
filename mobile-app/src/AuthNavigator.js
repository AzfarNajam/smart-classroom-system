import React from 'react';
import {NavigationContainer} from '@react-navigation/native';
import {createStackNavigator} from '@react-navigation/stack';
import SignInScreen from './Screens/AuthScreens/SignInScreen';
import Signup from './Screens/AuthScreens/SignUp';


const Stack = createStackNavigator();

const AuthNavigator = () => {
  return (
   
      <Stack.Navigator screenOptions={{header: () => null}}>
        <Stack.Screen name="Login" component={SignInScreen} />
        <Stack.Screen name="Signup" component={Signup} /> 
      </Stack.Navigator>

  );
};

export default AuthNavigator;
