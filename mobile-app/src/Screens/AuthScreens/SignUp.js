import 'react-native-gesture-handler';
import React, { useState } from 'react';
import { SafeAreaView, View, Text, TextInput, Image, ImageBackground, Button, Alert, StyleSheet } from 'react-native';
import Icon from 'react-native-vector-icons/MaterialIcons';
import { ScrollView } from 'react-native-gesture-handler';




const SignUp = ({ navigation }) => {
  const [Email, setEmail] = useState('');
  const [Name, setName] = useState('');
  const [Password, setPassword] = useState('');
  const [ConfirmPass, setConfirmPass] = useState('');
  const [_status, setStatus] = useState('')
  const [SuccessMsg, setSuccessmsg] = useState(false)

  const body = {
    name: Name,
    email: Email,
    password: Password,
    password2: ConfirmPass
  }
  const HandleSubmit = async () => {
    console.log(body);  
    navigation.navigate('Login')
  }





  return (
    <SafeAreaView
      style={{ paddingHorizontal:15, flex: 1,  }}>
      {/* <ImageBackground source={require('../../../assests/omer1.jpg')} style={{ paddingHorizontal: 20, height: '100%' }}> */}
        <ScrollView showsVerticalScrollIndicator={false}>
          <View style={{ flexDirection: 'row',  display: 'flex', justifyContent: 'center' }}>

            {/* <Image
              style={STYLES.btnImages}
              source={require('../../../assests/LOGO-01.png')}
            /> */}
          </View>
          <View style={{ marginTop: 70,margin:10 }}>
            <Text style={{ fontSize: 30, fontWeight: 'bold', color: 'black' }}>
              Please fill the fields,
            </Text>

          </View>
          


                <View>
                  <Icon
                    name="person-outline"
                    color={'black'}
                    size={28}
                    style={styles.inputIcon}
                  />

                  <TextInput
                    value={Name}
                    style={styles.inputStyle}
                    placeholderTextColor="black"
                    name="fullName"
                    placeholder="Full Name"
                    onChangeText={(e) => setName(e)}
                
                  />
                 
                </View>
                <View>
                  <Icon
                    name="mail-outline"
                    color={'black'}
                    size={28}
                    style={styles.inputIcon}
                  />
                  <TextInput
                    value={Email}
                    style={styles.inputStyle}
                    placeholderTextColor="black"
                    name="email"
                    placeholder="Email Address"
                    keyboardType="email-address"
                    onChangeText={(e) => setEmail(e)}
                  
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
                    value={Password}
                    style={styles.inputStyle}
                    placeholderTextColor="black"
                    name="password"
                    onChangeText={(e) => setPassword(e)}
                  
                    placeholder="Password"
                    secureTextEntry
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
                    value={ConfirmPass}
                    style={styles.inputStyle}
                    placeholderTextColor="black"
                    name="confirmPassword"
                    placeholder="Confirm Password"
                    onChangeText={(e) => setConfirmPass(e)}
               
                    secureTextEntry
                  />
                 
                </View>
                <Button
                  color="#28388f"
                  title='SignUp'
                  // disabled={!isValid}
                  onPress={() => HandleSubmit()}
                />
              
        </ScrollView>
      {/* </ImageBackground> */}
    </SafeAreaView>
  );
};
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

export default SignUp;
