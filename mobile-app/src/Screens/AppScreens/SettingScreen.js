import React from 'react';
import { View, StyleSheet,Text } from 'react-native';

const SettingScreen = () => {
  return (
    <View style={styles.container}>
       <Text style={{fontSize: 27, fontWeight: 'bold', color: 'black',marginBottom:30}}>
            Settings
          </Text>
      <View style={styles.verticalContainer} >
      <Text
            style={[
              styles.tabText,
             styles.selectedTabText,{marginLeft:10}
            ]}
          >
            Profile Settings
          </Text>
      </View>
      <View style={styles.verticalContainer} >
      <Text
            style={[
              styles.tabText,
             styles.selectedTabText,{marginLeft:10}
            ]}
          >
            Support
          </Text>
      </View>
      <View style={styles.verticalContainer} >
      <Text
            style={[
              styles.tabText,
             styles.selectedTabText,{marginLeft:10}
            ]}
          >
            About
          </Text>
      </View>
      <View style={styles.verticalContainer} >
      <Text
            style={[
              styles.tabText,
             styles.selectedTabText,{color:'red',marginLeft:'40%'}
            ]}
          >
            Logout
          </Text>
      </View>
    </View>
  );
};
const styles = StyleSheet.create({
  container: {
    flex: 1,
    flexDirection: 'column',
    padding: 16,
  },
  verticalContainer: {
    flex: 0.1,
    backgroundColor: 'lightgray',
    borderRadius:10,
    marginBottom: 16,
  },
  tabText: {
    marginLeft:'35%',
    fontSize: 16,
    fontWeight: 'bold',
    color: '#333',
    marginTop:10,
    
  },
  selectedTabText: {
    color: 'black',
  },
});
export default SettingScreen;