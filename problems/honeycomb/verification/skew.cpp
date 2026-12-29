#include <algorithm>
#include <array>
#include <bit>
// Two-column transfer on the quotient by (2k,2j), with a reflected witness.
#include <string>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

using Word=unsigned __int128;
using Table=std::vector<Word>;
using Digits=std::array<uint64_t,8>;
constexpr Word base=Word(1)<<54;

// Most significant limb first, base 2^32.
Digits product(Word a,Word b) {
  Digits p{};
  for(int i=0;i<4;++i){
    uint64_t carry=0;
    for(int j=0;j<4;++j){
      uint64_t x=uint64_t(uint32_t(a>>(32*i)))*uint32_t(b>>(32*j))+carry+p[7-i-j];
      carry=x>>32;
      p[7-i-j]=uint32_t(x);
    }
    p[3-i]=carry;
  }
  return p;
}
std::string dec(Word x) {
  std::string s;
  do { s.push_back('0'+x%10); x/=10; } while(x);
  std::reverse(s.begin(),s.end());
  return s;
}
struct Sum {
  Digits a{};
  void add(Word x,Word y) {
    auto t=product(x,y);
    for(int j=0;j<8;++j) a[j]+=t[j];
  }
  void print() {for(auto x:a) std::cout << " " << x;}
};
int bits(Word x) {
  auto top=uint64_t(x>>64);
  return top ? 128-std::countl_zero(top) : 64-std::countl_zero(uint64_t(x));
}
// One vertical dimer option, with its two horizontal continuations.
void gate(Table& v,int i,int h) {
  int a=1<<i,b=1<<((i+1)%h);
  auto step=[&](int m){
    Word x=v[m],y=v[m+a],z=v[m+b],t=v[m+a+b];
    v[m]=2*x+y+z+t;
    v[m+a]=x+z;
    v[m+b]=x+y;
    v[m+a+b]=x;
  };
  if(i+1==h) {
    for(int m=0;m<a;m+=2) step(m);
  } else {
    for(int m=0;m<int(v.size());m+=4*a)
      for(int k=m;k<m+a;++k) step(k);
  }
}
// A site in the left column of its row is processed before the right.
std::vector<int> order(int h,int k){
  std::vector<int> before(h);
  for(int y=0;y<h;++y) {
    int a=(y+h-1)%h,b=y;
    if((y+std::min(y,2*k))%2) std::swap(a,b);
    before[b] |= 1<<a;
  }
  int used=0;
  std::vector<int> gates;
  for(int j=0;j<h;++j) {
    int i=0;
    while(i<h && ((used>>i&1) || (before[i]&~used))) ++i;
    if(i==h) throw std::logic_error("cyclic order");
    used |= 1<<i;
    gates.push_back(i);
  }
  return gates;
}
void certify(int j,int k,int rounds) {
  int h=2*j;
  if(!(2<=j && j<=11 && 0<=k && k<j)) throw std::invalid_argument("j,k");

  auto steps=order(h,k);
  int n=1<<h;
  Table v(n,Word(1)<<107);
  for(int t=0;t<rounds;++t) {
    int passed=0;
    for(int i:steps) {
      gate(v,i,h);
      ++passed;
      if(passed%8==0 || passed==h) {
        Word m=*std::max_element(v.begin(),v.end());
        int shift=bits(m)-108;
        if(shift<0) throw std::logic_error("shift");
        for(auto&x:v)x>>=shift;
      }
    }
  }
  if(v[0]!=*std::max_element(v.begin(),v.end()) ||
     *std::min_element(v.begin(),v.end())==0) throw std::logic_error("witness");
  // Two exact unshifted transforms of 54-bit halves.
  Table a(n),b(n);
  for(int m=0;m<n;++m){a[m]=v[m]%base;b[m]=v[m]/base;}
  for(int i:steps){gate(a,i,h);gate(b,i,h);}
  // The compressed image for the component envelope fits 126 bits.
  int s=std::max(0,(7*h+2)/3-18);
  Word l=0,d=1,u=0,e=1;
  Sum den,lo,hi;
  for(int m=0;m<n;++m) {
    Word r=(b[m]<<(54-s))+(a[m]>>s);
    if(m==0 || product(r,d)<product(l,v[m])){l=r;d=v[m];}
    if(m==0 || product(r+1,e)>product(u,v[m])){u=r+1;e=v[m];}
    int p=0;
    for(int y=0;y<h;++y) p|=((m>>y)&1)<<((2*k+h-y)%h);
    den.add(v[p],v[m]);lo.add(v[p],a[m]);hi.add(v[p],b[m]);
  }
  std::cout << j << " " << k << " " << s << " " << dec(l) << " " << dec(d) << " " << dec(u) << " " << dec(e);
  den.print();lo.print();hi.print();
  std::cout << std::endl;

}
int main() {
  for(int k=1;k<=6;++k)
    for(int j=k+1;j<=(k<=3?11:8);++j) certify(j,k,22);
}
