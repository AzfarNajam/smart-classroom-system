import React, { useState } from 'react';
import { View, Text, TouchableOpacity, FlatList } from 'react-native';


const HomeScreen = () => {
  const [selectedTab, setSelectedTab] = useState('All');
  const [filteredData, setFilteredData] = useState(['All','Nmae']); // Assuming you have a data array

  const handleTabChange = (tab) => {
    setSelectedTab(tab);

    if (tab === 'All') {
      setFilteredData(filteredData);
    } else {
      const filtered = filteredData.filter((item) => item.category === tab);
      setFilteredData(filtered);
    }
  };

  return (
    <View style={styles.container}>
      <View style={styles.tabContainer}>
        <TouchableOpacity
          style={[
            styles.tabButton,
            selectedTab === 'All' && styles.selectedTabButton,
          ]}
          onPress={() => handleTabChange('All')}
        >
          <Text
            style={[
              styles.tabText,
              selectedTab === 'All' && styles.selectedTabText,
            ]}
          >
            All
          </Text>
        </TouchableOpacity>
        <TouchableOpacity
          style={[
            styles.tabButton,
            selectedTab === 'Category 1' && styles.selectedTabButton,
          ]}
          onPress={() => handleTabChange('Category 1')}
        >
          <Text
            style={[
              styles.tabText,
              selectedTab === 'Category 1' && styles.selectedTabText,
            ]}
          >
            Living Room
          </Text>
          
        </TouchableOpacity>
        <TouchableOpacity
          style={[
            styles.tabButton,
            selectedTab === 'Category 2' && styles.selectedTabButton,
          ]}
          onPress={() => handleTabChange('Category 2')}
        >
          <Text
            style={[
              styles.tabText,
              selectedTab === 'Category 2' && styles.selectedTabText,
            ]}
          >
            Bed Room
          </Text>
        </TouchableOpacity>
        <TouchableOpacity
          style={[
            styles.tabButton,
            selectedTab === 'Category 3' && styles.selectedTabButton,
          ]}
          onPress={() => handleTabChange('Category 3')}
        >
          <Text
            style={[
              styles.tabText,
              selectedTab === 'Category 3' && styles.selectedTabText,
            ]}
          >
            Others
          </Text>
        </TouchableOpacity>
       
        
      </View>
      <View style={{alignItems:'center',justifyContent:'center',flexDirection:'row',flex:5}}>

      <TouchableOpacity
          style={[
            styles.tabButton,
            styles.selectedTabButton,
          ]}
       
        >
          <Text
            style={[
              styles.tabText,
             styles.selectedTabText,
            ]}
          >
            Add Device
          </Text>
        </TouchableOpacity>
</View>
      <FlatList
        data={filteredData}
        //keyExtractor={(item) => item.id.toString()} // Assuming each item has a unique "id" property
        renderItem={({ item }) => (
          <Text style={styles.listItem}>{item.name}</Text> // Assuming each item has a "name" property
        )}
      />
    </View>
  );
};
const styles = {
  container: {
    flex: 1,
    padding: 20,
  },
  tabContainer: {
    flexDirection: 'row',
    marginBottom: 20,
  },
  tabButton: {
    marginRight: 5,
    paddingVertical: 5,
    paddingHorizontal: 10,
    borderRadius: 5,
    backgroundColor: '#f0f0f0',
  },
  selectedTabButton: {
    backgroundColor: '#28388f',
  },
  tabText: {
    fontSize: 16,
    fontWeight: 'bold',
    color: '#333',
  },
  selectedTabText: {
    color: '#fff',
  },
  listItem: {
    fontSize: 16,
    marginBottom: 3,
  },
};
export default HomeScreen;