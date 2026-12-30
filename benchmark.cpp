#include <algorithm>
#include <chrono>
#include <iostream>
#include <vector>
#include <random>
#include <set>
#include <numeric>
using namespace std;
using Clock=chrono::steady_clock;
__attribute__((noinline)) bool test(unsigned a,unsigned b,unsigned c,unsigned d){
 volatile unsigned l=(a|b)&(c|d),r=(a&c)|(a&d)|(b&c)|(b&d);
 return l==r;
}
__attribute__((noinline)) bool run(int n){
 unsigned m=1u<<n;
 for(unsigned a=0;a<m;a++)for(unsigned b=0;b<m;b++)
 for(unsigned c=0;c<m;c++)for(unsigned d=0;d<m;d++)
 if(!test(a,b,c,d))return false;
 return true;
}
double bench(int n,int reps){
 auto start=Clock::now();
 for(int i=0;i<reps;i++)if(!run(n))abort();
 return chrono::duration<double,nano>(Clock::now()-start).count()/reps;
}
int main(){
 double fast=bench(1,1000000);
 for(int n=1;n<=8;n++)cout<<n<<" "<<bench(n,max(1,int(10000000LL/(1LL<<(4*n)))))<<" "<<fast<<endl;
}
