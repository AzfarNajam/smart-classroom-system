import 'react-native-gesture-handler';
import React, {useState, useEffect} from 'react';
import {
  SafeAreaView,
  View,
  Text,
  TextInput,
  ImageBackground,
  Button,
  StyleSheet,
} from 'react-native';
import Icon from 'react-native-vector-icons/MaterialIcons';
import {ScrollView, TouchableOpacity} from 'react-native-gesture-handler';

const SignInScreen = ({navigation}) => {
  

  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [SuccessMsg, setSuccessmsg] = useState(false);

  const HandleSubmitt = () => {
    const body = {
      email: email,
      password: password,
    };
    console.log(body, 'FOR API CALL');
    
   navigation.navigate('HomeScreen');
  };

  return (
    <SafeAreaView
      style={{
        paddingHorizontal: 25,
        flex: 1,
        alignItems: 'center',
        flexDirection: 'row',
      }}>
      {/* <ImageBackground source={require('../../../assests/omer1.jpg')} style={{ paddingHorizontal: 20, height: '100%' }}> */}
      <ScrollView showsVerticalScrollIndicator={false}>
        <View
          style={{
            flexDirection: 'row',
            marginTop: 30,
            display: 'flex',
            justifyContent: 'center',
          }}></View>
        <View style={{marginTop: 10, marginBottom: 25}}>
          <Text style={{fontSize: 27, fontWeight: 'bold', color: 'black'}}>
            Welcome Back,
          </Text>
          <Text style={{fontSize: 19, fontWeight: 'bold', color: 'black'}}>
            Sign in to continue
          </Text>
        </View>
        <View>
          <Icon
            name="mail-outline"
            color={'black'}
            size={28}
            style={styles.inputIcon}
          />
          <TextInput
            value={email}
            style={styles.inputStyle}
            placeholderTextColor="black"
            onChangeText={e => setEmail(e)}

            placeholder="E-mail"
          />
        </View>
        <View>
          <Icon
            name="lock-outline"
            color={'black'}
            size={28}
            style={styles.inputIcon}
          />
          <TextInput
            value={password}
            style={styles.inputStyle}
            placeholderTextColor="black"
            onChangeText={e => setPassword(e)}
            placeholder="Password"
           
            secureTextEntry={true}
          />
        </View>
        <Button
          color="#28388f"
          title="login"
          
         
          onPress={() => HandleSubmitt()}
          // onPress={()=>navigation.navigate('HomeScreen')}
        />

        <View
          style={{
            flexDirection: 'row',
            alignItems: 'flex-end',
            justifyContent: 'center',
            marginTop: 40,
            marginBottom: 20,
          }}>
          <Text style={{color: 'gray', fontWeight: 'bold'}}>
            Don`t have an account ?
          </Text>
          <TouchableOpacity onPress={() => navigation.navigate('Signup')}>
            <Text style={{color: 'pink', fontWeight: 'bold'}}>Sign up</Text>
          </TouchableOpacity>
        </View>
      </ScrollView>
      {/* </ImageBackground> */}
    </SafeAreaView>
  );
};

export default SignInScreen;
const styles = StyleSheet.create({
  inputStyle: {
    color: 'black',
    borderWidth: 2,
    borderRadius: 10,
    paddingLeft: 60,
    borderColor: 'black',
    padding: 18,
    marginBottom: 25,
    fontSize: 18,
  },
  inputIcon: {paddingLeft: 10, marginTop: 19, position: 'absolute'},
});
