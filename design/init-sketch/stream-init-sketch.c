/* Transcription of the three-image set (stream-set-1/2/3.png),
   made 2026-12-12 evening in the Alpha chat. Sketch / proposal,
   nothing adopted. One correction vs the images: step 9's
   coordinate formula read "80" where "8O" (eight times O) is meant.
   Steps 21/32 and 22/33 are near-duplicates in the images
   (receive/receive2, replay/replay2) and are kept as drawn. */

// STREAM: append-only log of acts.
// Boards hold state. Moves change it.
// Illegal moves refuse. No partial writes.
//
// Mark -> distinction -> relations ->
// coordinate, phase, roles, kinds.
// INITIATE opens a child board.
// Address is board path + c + phase.
// Scale is path depth, not wider fields.
//
// Enacted/reported/projected stay apart.
// PROMOTE is the only crossing.
// Missing data has a type.
// No default, bottom, or invented join.
//
// Grants only narrow.
// Quantities conserve.
// Sample reads. Begin opens. End closes.
// Settle posts. Undo reverses.
//
// Sender and receiver keep the fold.
// Send opener + signifier.
// Receiver recomputes or refuses.
// Replay folds the log to state.

#include <stdint.h>
static const uint8_t arity[4]={0,0,1,2};
// empty/mark/enclose/beside
// 1 recognition
int read_expr(const uint8_t **p,const uint8_t *end){
  if(*p>=end)return -1;uint8_t tag=*(*p)++;
  if(tag>3)return -1;
  for(int i=0;i<arity[tag];i++)
    if(read_expr(p,end)<0)return -1;
  return tag;}
// 2 meaning containment
int contain(uint32_t *parent,int32_t *member,
  uint32_t b,uint32_t m){parent[m]=b;
  int32_t before=member[m];member[m]=1;
  return 1-before;}
// 3 cross D into/out
int cross(int32_t *member,uint32_t x,int d){
  int32_t before=member[x];member[x]=d?0:1;
  return member[x]-before;}
// 4 call A is/is-not R=2D+A
int relation(int d,int a){return (d<<1)|a;}
// 5 acts 8
int act(int r,int d){return (r<<1)|d;}
// 6 modality M fact/possible 16
int modality(int a,int m){return (m<<3)|a;}
// 7 frame F enacted/reported 32
int frame(int x,int f){return (f<<4)|x;}
// 8 sign S record/resource 64
int sign(int x,int s){return (s<<5)|x;}
// 9 same O self/other 128
// c=64F+32S+16M+8O+2R+D
int coord(int f,int s,int m,int o,int r,int d){
  return 64*f+32*s+16*m+8*o+2*r+d;}
// 10 phase sample/end/begin/instant 512
int form(int c,int phase){return (phase<<7)|c;}
// 11 crossings sense/actuate/realise/
// anticipate/record
int crossing(int kind){return kind;}
// 12 roles subject object kind measure
typedef struct{uint32_t s,o,k;int64_t m;} Fact;
// 13 kind trees parent chain
int is_kind(uint32_t *parent,uint32_t x,uint32_t k){
  while(x){if(x==k)return 1;x=parent[x];}
  return 0;}
// 14 INITIATE child board
typedef struct{uint32_t parent,purpose,
  horizon,pace;uint8_t stratum,suspend,reason;} Board;
// 15 address board path+c+phase
typedef struct{uint32_t board;uint8_t c,phase;} Addr;
// 16 strata PROMOTE sole crossing
int promote(Fact f,int from,int to){
  return from!=to&&to==0;}
// 17 legal moves only
int legal(Board b,Addr a,Fact f,State s){
  return address_ok(a)&&roles_ok(f)
    &&phase_ok(a,s)&&grant_live(s)
    &&stratum_ok(b,a)&&conserves(f,s)
    &&amend_guards(f,s);}
// 18 lifecycle suspended resume
int resume(Board b,State s){
  return b.suspend&&horizon_remains(b,s);}
// 19 quantities transfer sum zero
int transfer(Book *a,Book *b,int64_t q){
  a->balance-=q;b->balance+=q;return 0;}
// 20 variant homomorphism
int variant_ok(Map h){return preserves(h,
  COMPOSE|CONSERVE|REFUSE|PHASE|STRATA);}
// 21 transmission hold fold
int receive(State *s,Addr a,Fact f){
  return legal(s->board,a,f,*s)?
    apply(s,a,f):refuse(a);}
// 22 seals replay fold
State replay(Entry *e,size_t n){
  State s=genesis();
  for(size_t i=0;i<n;i++)
    apply(&s,e[i].a,e[i].f);
  return s;}
// 23 seed definitions
int define(State *s,Definition d){
  return check(d)&&record(s,d)
    &&activate(s,d);}
// 24 root authority supplied
typedef struct{uint32_t principal,scope;
  int64_t limit;uint32_t uses,
  valid_from,valid_to;} Grant;
// 25 genesis kind/unit/books
int genesis_books(State *s){
  kind(s,"kind");unit(s,GENESIS_UNIT);
  book(s,ROOT,GENESIS_UNIT);return seal(s);}
// 26 root board
Board root={0,PURPOSE,HORIZON,PACE,
  ENACTED,0,ROOT};
// 27 first legal domain act
int first_act(State *s,Addr a,Fact f){
  return legal(s->board,a,f,*s)?
    apply(s,a,f):refuse(a);}
// 28 child boards contacts
int spawn(State *s,Board p,Board c){
  return attenuates(p,c)&&contact(s,p,c);}
// 29 quantities exchange
int settle(State *s,Fact f){
  return conserves(f,*s)&&apply(s,f.a,f);}
// 30 Reader views labelled
View view(State s,int kind){
  return derive(s,kind,LABELS|NO_SUPREMUM);}
// 31 transmission opener+signifier
int send(State s,Addr a,Fact f){
  return emit(opener(a),signifier(f));}
// 32 receive recompute or refuse
int receive2(State *s,Addr a,Fact f){
  return legal(s->board,a,f,*s)?
    apply(s,a,f):refuse(a);}
// 33 seal replay fold
State replay2(Entry *e,size_t n){
  State s=genesis();
  for(size_t i=0;i<n;i++)
    apply(&s,e[i].a,e[i].f);
  return s;}

// Laws
// composition only by legal move
// absence kinds are positions
// boards relate by contact/promotion
// no invented join/default/bottom
// authority only narrows
// quantities conserve per unit/stratum
// projected quantities cover nothing
// sample observes, begin opens
// end closes, settle posts, undo reverses
// sender/receiver hold fold
// scale lives in path
