import React from 'react';
import { View,Text } from 'react-native';

const AddDevice = () => {
  return (
    <View style={styles.container}>
      <View style={styles.topContainer} >
     
          <Text
            style={[
              styles.tabText,
             styles.selectedTabText,
            ]}
          >
            Quick Pairing
          </Text>
      
      </View>
    <View style={styles.grayContainer} >
    <Text
            style={[
              styles.tabText,
             styles.selectedTabText,{color:'black',marginTop:5,marginLeft:5}
            ]}
          >
            Scan QR Code
          </Text>
    </View>
    <View style={styles.grayContainer} >
    <Text
            style={[
              styles.tabText,
             styles.selectedTabText,{color:'black',marginTop:5,marginLeft:5}
            ]}
          >
            Sound Pairing
          </Text>
    </View>
    <View style={styles.grayContainer} >
    <Text
            style={[
              styles.tabText,
             styles.selectedTabText,{color:'black',marginTop:5,marginLeft:5}
            ]}
          >
            Bluetooth Pairing
          </Text>
    </View>
    <View style={styles.grayContainer} >
    <Text
            style={[
              styles.tabText,
             styles.selectedTabText,{color:'black',marginTop:5,marginLeft:5}
            ]}
          >
            Link Accounts
          </Text>
    </View>
    <View style={styles.grayContainer} >
    <Text
            style={[
              styles.tabText,
             styles.selectedTabText,{color:'black',marginTop:5,marginLeft:5}
            ]}
          >
            Remote Control
          </Text>
    </View>
    <View style={styles.grayContainer} >
    <Text
            style={[
              styles.tabText,
             styles.selectedTabText,{color:'black',marginTop:5,marginLeft:5}
            ]}
          >
            HomeKit
          </Text>
    </View>
  </View>
  );
};
const styles = {
  container: {
    flex: 1,
    flexDirection: 'row',
    flexWrap: 'wrap',
    
  },
  grayContainer: {
    margin:10,
    width: '45%', // Adjust the width as per your layout requirements
    height: 100, // Adjust the height as per your layout requirements
    backgroundColor: 'lightgray',
    borderRadius:10,
  },
  topContainer: {
    margin:10,
    width: '95%', // Adjust the width as per your layout requirements
    height: 100, // Adjust the height as per your layout requirements
    backgroundColor:"#28388f",
    borderRadius:10,
  },
  
  
  
  tabText: {
    marginLeft:'35%',
    fontSize: 16,
    fontWeight: 'bold',
    color: '#333',
    marginTop:30,
    
  },
  selectedTabText: {
    color: '#fff',
  },
  
};

export default AddDevice;