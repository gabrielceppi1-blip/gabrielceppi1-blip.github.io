#include <windows.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define COBJMACROS
#include <d3dcommon.h>
typedef HRESULT (WINAPI*PC)(LPCVOID,SIZE_T,LPCSTR,const void*,void*,LPCSTR,LPCSTR,UINT,UINT,ID3DBlob**,ID3DBlob**);
typedef HRESULT (WINAPI*PD)(LPCVOID,SIZE_T,UINT,LPCSTR,ID3DBlob**);
/* fx.exe liste.txt : une ligne = "fichier.hlsl ps_5_0" ; dit : fichier ms octets instructions lectures */
int main(int c,char**v){HMODULE h=LoadLibraryA("d3dcompiler_47.dll");char w[MAX_PATH];GetModuleFileNameA(h,w,MAX_PATH);fprintf(stderr,"%s\n",w);PC C=(PC)(void*)GetProcAddress(h,"D3DCompile");PD D=(PD)(void*)GetProcAddress(h,"D3DDisassemble");UINT fl=c>2?strtoul(v[2],0,0):(1<<14)*0;
 FILE*l=fopen(v[1],"r");char f[600],t[20];LARGE_INTEGER q,a,b;QueryPerformanceFrequency(&q);while(fscanf(l,"%599s %19s",f,t)==2){FILE*s=fopen(f,"rb");if(!s){printf("%s ABSENT\n",f);continue;}fseek(s,0,2);long n=ftell(s);rewind(s);char*B=malloc(n+1);fread(B,1,n,s);fclose(s);ID3DBlob*o=0,*e=0;QueryPerformanceCounter(&a);HRESULT r=C(B,n,f,0,0,"main",t,fl,0,&o,&e);QueryPerformanceCounter(&b);double ms=(b.QuadPart-a.QuadPart)*1000./q.QuadPart;
  if(r<0||!o){printf("%s ERREUR %.0f %.200s\n",f,ms,e?(strstr((char*)ID3D10Blob_GetBufferPointer(e),"error")?strstr((char*)ID3D10Blob_GetBufferPointer(e),"error"):(char*)ID3D10Blob_GetBufferPointer(e)):"?");}else{ID3DBlob*d=0;D(ID3D10Blob_GetBufferPointer(o),ID3D10Blob_GetBufferSize(o),0,0,&d);char*x=(char*)ID3D10Blob_GetBufferPointer(d);int ins=0,tx=0,lo=0;char*p=strstr(x,"Approximately ");if(p)ins=atoi(p+14);for(p=x;(p=strstr(p,"\n"));p++){char*k=p+1;while(*k==' ')k++;if(!strncmp(k,"sample",6)||!strncmp(k,"ld_indexable",12)||!strncmp(k,"ld ",3)||!strncmp(k,"gather",6))tx++;if(!strncmp(k,"loop",4))lo++;}printf("%s ok %.0f ms %ld octets %d instructions %d lectures %d boucles\n",f,ms,(long)ID3D10Blob_GetBufferSize(o),ins,tx,lo);}fflush(stdout);free(B);}return 0;}
