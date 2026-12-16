import { Pressable, StyleSheet, Text, View } from 'react-native';

export function FeatureCard({ icon, title, description, onPress }: { icon: string; title: string; description: string; onPress?: () => void }) {
  return <Pressable onPress={onPress} style={({ pressed }) => [styles.card, pressed && styles.pressed]}>
    <View style={styles.icon}><Text style={styles.iconText}>{icon}</Text></View>
    <View style={styles.copy}><Text style={styles.title}>{title}</Text><Text style={styles.description}>{description}</Text></View>
    <Text style={styles.chevron}>›</Text>
  </Pressable>;
}
const styles = StyleSheet.create({card:{backgroundColor:'#FFF9ED',borderColor:'#E8E6F1',borderWidth:1,borderRadius:18,padding:16,marginBottom:12,flexDirection:'row',alignItems:'center'},pressed:{opacity:.75},icon:{width:42,height:42,borderRadius:14,backgroundColor:'#E5EEE8',alignItems:'center',justifyContent:'center'},iconText:{fontSize:20},copy:{flex:1,marginHorizontal:12},title:{fontSize:16,fontWeight:'700',color:'#113E36'},description:{fontSize:13,lineHeight:18,color:'#687076',marginTop:3},chevron:{fontSize:28,color:'#15594C'}});
