// STREAM init sketch: supplied reader -> genesis -> boards -> legal fold -> Reader/profile
// Proposal only; unresolved: generator proof, root trust, genesis unit, F-bit, canonical state.
#include <stdint.h>
#include <stddef.h>
#include <string.h>
static const uint8_t arity[4]={0,0,1,2}; // empty mark enclose beside
int read_expr(const uint8_t **p,const uint8_t *end,int depth){
 if(depth>128||*p>=end)return -1;uint8_t tag=*(*p)++;
 if(tag>3)return -1;
 for(int i=0;i<arity[tag];i++)if(read_expr(p,end,depth+1)<0)return -1;
 return tag;}
int parse_all(const uint8_t *p,size_t n){const uint8_t *e=p+n;
 return read_expr(&p,e,0)>=0&&p==e?0:-1;}
typedef struct{uint32_t s,o,k;int64_t m;} Fact;
typedef struct{uint32_t parent,purpose,horizon,pace;uint8_t stratum,suspend,reason;} Board;
typedef struct{uint32_t board;uint8_t c,phase;} Addr;
typedef struct{uint32_t principal,scope;int64_t limit;uint32_t uses,valid_from,valid_to;} Grant;
typedef struct{uint32_t board,unit,owner;int64_t balance,reserved;} Book;
typedef struct{Addr a;Fact f;int code;} Entry;
typedef struct{Board board;Grant *grants;size_t ngrants;Book *books;size_t nbooks;
 Entry *log;size_t n,cap;uint64_t clock;} State;
int coord(int f,int s,int m,int o,int r,int d){return 64*f+32*s+16*m+8*o+2*r+d;}
int form(int c,int phase){return (phase<<7)|c;}
int legal(State *s,Addr a,Fact f){
 if(a.c>127||a.phase>3)return 500;
 if(!f.s)return 704;
 if(a.phase==1&&!open_item(s,a))return 603;
 if(!grant_live(s,f))return 705;
 if(s->board.stratum!=a.c/64)return 601;
 if(!conserves(s,f))return 703;
 return amend_guards(s,f)?0:707;}
int apply(State *s,Addr a,Fact f){int code=legal(s,a,f);
 if(code){append_refusal(s,a,f,code);return code;}
 stage(s,a,f);commit(s);append_entry(s,a,f,0);return 0;}
int stream_init(State *s,const uint8_t *seed,size_t n){
 memset(s,0,sizeof *s);
 if(parse_all(seed,n))return -1;
 if(define_seed(s,seed,n))return -1;
 root_grant(s);genesis_kind_unit_books(s);
 s->board=(Board){0,PURPOSE,HORIZON,PACE,0,0,0};
 return seal(s);}
State replay(Entry *e,size_t n){State s;stream_init(&s,SEED,SEED_N);
 for(size_t i=0;i<n;i++)apply(&s,e[i].a,e[i].f);return s;}
typedef struct{int kind;State *s;} View;
View reader(State *s,int kind){return (View){kind,s};}
typedef struct{const char *name;int (*homomorphism)(void);} Profile;
int profile_ok(Profile p,State *s){return p.homomorphism()&&all_legal(s);}
