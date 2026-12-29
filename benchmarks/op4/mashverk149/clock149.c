#include <CoreAudio/CoreAudio.h>
#include <CoreFoundation/CoreFoundation.h>
#include <stdio.h>
#include <unistd.h>
#include <string.h>
static OSStatus get(AudioObjectID obj,AudioObjectPropertySelector key,void *result,UInt32 *n) {
 AudioObjectPropertyAddress prop={key,kAudioObjectPropertyScopeGlobal,kAudioObjectPropertyElementMain};
 return AudioObjectGetPropertyData(obj,&prop,0,NULL,n,result);
}
int main(void) {
 AudioDeviceID list[256]; UInt32 n=sizeof(list);
 if(get(kAudioObjectSystemObject,kAudioHardwarePropertyDevices,list,&n))return 1;
 for(int i=0;i<n/sizeof(*list);i++){
  char name[256]={0}; CFStringRef title=NULL;UInt32 l=sizeof(title);
  if(get(list[i],kAudioObjectPropertyName,&title,&l)||!title)continue;
  CFStringGetCString(title,name,sizeof(name),kCFStringEncodingUTF8);CFRelease(title);
  if(!strstr(name,"Digitone II"))continue;
  for(int j=0;j<4;j++) {
   UInt32 active=0;l=sizeof(active);
   OSStatus ec=get(list[i],kAudioDevicePropertyDeviceIsRunningSomewhere,&active,&l);
   AudioTimeStamp t={0};OSStatus err=AudioDeviceGetCurrentTime(list[i],&t);
   printf("%s USB clock status %d, running %u (%d) flags %u, samples %.1f\n",name,err,active,ec,t.mFlags,t.mSampleTime);
   usleep(300000);
  }
  return 0;
 }
 printf("Digitone II audio device not found\n");
 return 2;
}
