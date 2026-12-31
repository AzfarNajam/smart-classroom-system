import React from 'react';
//import {createMaterialBottomTabNavigator} from '@react-navigation/material-bottom-tabs';
import { createBottomTabNavigator } from '@react-navigation/bottom-tabs';
import Icon from 'react-native-vector-icons/MaterialIcons';
import HomeScreen from './Screens/AppScreens/HomeScreen';
import ProfileScreen from './Screens/AppScreens/ProfileScreen';
import SettingScreen from './Screens/AppScreens/SettingScreen';
import AddDevice from './Screens/AppScreens/AddDevice';


const Tab = createBottomTabNavigator();
const AppNavigator=()=> {
  return (
    <Tab.Navigator
      initialRouteName="HomeScreen"
      screenOptions={{
          tabBarHideOnKeyboard: true,
          tabBarActiveTintColor: "#28388f",
          tabBarInactiveTintColor: "black",
          tabBarShowLabel: true,
          tabBarStyle: [
            {
              backgroundColor: 'white',
              height: 58,
              borderRadius: 40,
              paddingVertical: 10,
              marginRight: 10,
              marginLeft: 10,
              alignItems: 'center',
              position: 'absolute',
              paddingBottom: 10,
              marginBottom: 15,
            },       
          ]
      }}
      >
      <Tab.Screen
        name="Home"
        component={HomeScreen}
        options={{
          tabBarLabel: 'Home',
          tabBarIcon: ({focused}) => (
            <Icon
            name="home"
            color={focused?'#28388f':'black'}
            activeColor='white'
            size={28}
          />

          ),
        }}
      />
      <Tab.Screen name="AddDevice" component={AddDevice} 
        options={{
          tabBarLabel: 'Add Device',
          tabBarIcon: ({focused}) => (
            <Icon
            name="add-to-queue"
            color={focused?'#28388f':'black'}
            activeColor='white'
            size={28}
          />

          ),
        }}
      />
     
      <Tab.Screen name="Setting" component={SettingScreen}
        options={{
          tabBarLabel: 'Setting',
          tabBarIcon: ({focused}) => (
            <Icon
            name="settings"
            color={focused?'#28388f':'black'}
            activeColor='white'
            size={28}
          />

          ),
        }}
      />
       <Tab.Screen name="Profile" component={ProfileScreen} 
        options={{
          tabBarLabel: 'Profile',
          tabBarIcon: ({focused}) => (
            <Icon
            name="person-outline"
            color={focused?'#28388f':'black'}
            activeColor='white'
            size={28}
          />

          ),
        }}
      />
    </Tab.Navigator>
  );
}

  
export default AppNavigator;