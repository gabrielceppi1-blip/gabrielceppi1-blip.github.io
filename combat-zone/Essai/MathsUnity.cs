using System;
namespace UnityEngine{
public static class Mathf{public const float PI=(float)Math.PI,Deg2Rad=PI/180f,Rad2Deg=180f/PI;
public static float Max(float a,float b)=>a>b?a:b;public static int Max(int a,int b)=>a>b?a:b;public static float Min(float a,float b)=>a<b?a:b;public static int Min(int a,int b)=>a<b?a:b;
public static float Exp(float a)=>(float)Math.Exp(a);public static float Sqrt(float a)=>(float)Math.Sqrt(a);public static float Sin(float a)=>(float)Math.Sin(a);public static float Cos(float a)=>(float)Math.Cos(a);public static float Atan2(float a,float b)=>(float)Math.Atan2(a,b);public static float Abs(float a)=>Math.Abs(a);
public static float Clamp(float v,float a,float b)=>v<a?a:v>b?b:v;public static float Clamp01(float v)=>Clamp(v,0,1);public static float Lerp(float a,float b,float t)=>a+(b-a)*Clamp01(t);public static float InverseLerp(float a,float b,float v)=>a!=b?Clamp01((v-a)/(b-a)):0;
public static float Round(float a)=>(float)Math.Round(a);public static int Abs(int a)=>Math.Abs(a);public static float MoveTowards(float a,float b,float d)=>Math.Abs(b-a)<=d?b:a+Math.Sign(b-a)*d;}
public struct Vector2{public float x,y;public Vector2(float a,float b){x=a;y=b;}public static Vector2 zero=>default;public float magnitude=>Mathf.Sqrt(x*x+y*y);
public static Vector2 operator+(Vector2 a,Vector2 b)=>new(a.x+b.x,a.y+b.y);public static Vector2 operator-(Vector2 a,Vector2 b)=>new(a.x-b.x,a.y-b.y);public static Vector2 operator*(Vector2 a,float d)=>new(a.x*d,a.y*d);
public static Vector2 ClampMagnitude(Vector2 v,float m)=>v.magnitude>m?v*(m/v.magnitude):v;public static Vector2 MoveTowards(Vector2 a,Vector2 b,float d){var v=b-a;var m=v.magnitude;return m<=d||m==0?b:a+v*(d/m);}}
public struct Vector3{public float x,y,z;public Vector3(float a,float b,float c){x=a;y=b;z=c;}public static Vector3 zero=>default;public static Vector3 up=>new(0,1,0);
public float this[int i]{get=>i==0?x:i==1?y:z;set{if(i==0)x=value;else if(i==1)y=value;else z=value;}}
public float sqrMagnitude=>x*x+y*y+z*z;public float magnitude=>Mathf.Sqrt(sqrMagnitude);public Vector3 normalized{get{var m=magnitude;return m>1e-5f?this/m:zero;}}
public static Vector3 operator+(Vector3 a,Vector3 b)=>new(a.x+b.x,a.y+b.y,a.z+b.z);public static Vector3 operator-(Vector3 a,Vector3 b)=>new(a.x-b.x,a.y-b.y,a.z-b.z);public static Vector3 operator*(Vector3 a,float d)=>new(a.x*d,a.y*d,a.z*d);public static Vector3 operator*(float d,Vector3 a)=>a*d;public static Vector3 operator/(Vector3 a,float d)=>new(a.x/d,a.y/d,a.z/d);
public static bool operator==(Vector3 a,Vector3 b)=>(a-b).sqrMagnitude<9.99999944E-11f;public static bool operator!=(Vector3 a,Vector3 b)=>!(a==b);public override bool Equals(object o)=>o is Vector3 v&&this==v;public override int GetHashCode()=>0;
public static float Dot(Vector3 a,Vector3 b)=>a.x*b.x+a.y*b.y+a.z*b.z;public static Vector3 Lerp(Vector3 a,Vector3 b,float t)=>a+(b-a)*Mathf.Clamp01(t);
public static Vector3 MoveTowards(Vector3 a,Vector3 b,float d){var v=b-a;var m=v.magnitude;return m<=d||m==0?b:a+v*(d/m);}public static Vector3 ClampMagnitude(Vector3 v,float m)=>v.sqrMagnitude>m*m?v.normalized*m:v;}}
