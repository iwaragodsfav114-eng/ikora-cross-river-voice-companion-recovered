import { useState } from 'react';
import { SafeAreaView, ScrollView, StyleSheet, Text, TextInput, View } from 'react-native';
import { FeatureCard } from '@/components/FeatureCard';
import { askCompanion, CompanionMode } from '@/lib/api';

const modes: {icon:string; title:string; description:string; mode:CompanionMode}[] = [
  {icon:'◉', title:'Daily routine', description:'Get a simple, conversational check-in for your day.', mode:'daily-routine'},
  {icon:'⌁', title:'Farmer & extension agent', description:'Ask practical crop or animal questions in plain language.', mode:'farmer-extension-agent'},
  {icon:'♡', title:'Private health notes', description:'Capture what you are feeling and keep a personal record.', mode:'health-notes'},
];
export default function Home(){
  const [input,setInput]=useState(''); const [answer,setAnswer]=useState(''); const [busy,setBusy]=useState(false);
  async function submit(mode:CompanionMode){ if(!input.trim()) return; setBusy(true); try { const result=await askCompanion({text:input,mode}); setAnswer(result.answer ?? 'Your note was received.'); } catch { setAnswer('Demo mode: your prompt is ready to sync when the Ikora API is connected.'); } finally {setBusy(false);} }
  return <SafeAreaView style={s.safe}><ScrollView contentContainerStyle={s.container}>
    <Text style={s.eyebrow}>CROSS RIVER · VOICE COMPANION</Text><Text style={s.heading}>What do you need today?</Text><Text style={s.sub}>Ikora helps you ask, listen, reflect, and keep useful notes — with a voice-first experience.</Text>
    <View style={s.prompt}><Text style={s.promptLabel}>Ask Ikora</Text><TextInput value={input} onChangeText={setInput} placeholder="What are you feeling?" placeholderTextColor="#96A29D" multiline style={s.input}/><Text style={s.mic}>◉  Tap a feature below to continue</Text></View>
    {modes.map(x=><FeatureCard key={x.mode} {...x} onPress={()=>submit(x.mode)}/>)}
    {!!answer && <View style={s.answer}><Text style={s.answerTitle}>{busy?'Thinking…':'Ikora response'}</Text><Text style={s.answerText}>{answer}</Text></View>}
    <Text style={s.footer}>Your notes stay private on this device until you choose to sync.</Text>
  </ScrollView></SafeAreaView>
}
const s=StyleSheet.create({safe:{flex:1,backgroundColor:'#15594C'},container:{padding:24,paddingTop:34,backgroundColor:'#15594C',minHeight:'100%'},eyebrow:{color:'#B9D6C8',fontSize:12,fontWeight:'700',letterSpacing:1.4},heading:{color:'#FFF9ED',fontSize:34,fontWeight:'800',lineHeight:40,marginTop:12},sub:{color:'#D8E7DE',fontSize:16,lineHeight:23,marginTop:10,marginBottom:24},prompt:{backgroundColor:'#FFF9ED',borderRadius:20,padding:18,marginBottom:20},promptLabel:{color:'#15594C',fontWeight:'800',fontSize:14},input:{minHeight:72,color:'#113E36',fontSize:18,marginTop:8,textAlignVertical:'top'},mic:{color:'#687076',fontSize:12,marginTop:8},answer:{backgroundColor:'#E5EEE8',borderRadius:18,padding:16,marginTop:4},answerTitle:{fontWeight:'800',color:'#113E36'},answerText:{color:'#113E36',fontSize:15,lineHeight:22,marginTop:5},footer:{color:'#B9D6C8',fontSize:12,textAlign:'center',lineHeight:18,marginTop:20}});
