// モック用サンプル値（2026-12-04時点のつもり）。対象8件は棚卸し済みのもの
window.D={today:'2026-12-04',
pts:[
 {id:'rakuten',name:'楽天ポイント',short:'楽天',bal:12480,unit:'pt',yen:1,exp:'2026-12-15',expAmt:1850,expNote:'期間限定ポイント'},
 {id:'ana',name:'ANAマイレージクラブ',short:'ANA',bal:18600,unit:'マイル',yen:1.5,exp:'2026-12-31',expAmt:2400,expNote:'2023年12月積算分'},
 {id:'mercari',name:'メルペイ／メルカリポイント',short:'メルカリ',bal:2305,unit:'pt',yen:1,exp:'2026-12-10',expAmt:380,expNote:'キャンペーン付与分'},
 {id:'waon',name:'WAON POINT',short:'WAON',bal:1742,unit:'pt',yen:1,exp:'2026-12-31',expAmt:1742,expNote:'最終利用から1年'},
 {id:'recruit',name:'リクルートポイント',short:'リクルート',bal:4120,unit:'pt',yen:1,exp:'2027-05-18',expAmt:4120,expNote:'最終獲得から1年'},
 {id:'jre',name:'JRE POINT',short:'JRE',bal:3210,unit:'pt',yen:1,exp:'2027-06-30',expAmt:3210,expNote:'最終獲得から2年'},
 {id:'yuyu',name:'ゆうゆうポイント',short:'ゆうゆう',bal:640,unit:'pt',yen:1,exp:'2027-03-31',expAmt:120,expNote:'年度末失効分'},
 {id:'paypaybank',name:'PayPay銀行',short:'PayPay銀行',bal:1000,unit:'円',yen:1,exp:null,expAmt:0,expNote:'口座開設特典（現金）'}],
tasks:[
 {t:'楽天ウェブ検索 5回',p:'rakuten',g:5,done:true},{t:'楽天ポイントクラブ くじ',p:'rakuten',g:1,done:true},
 {t:'JRE POINT 毎日ログイン',p:'jre',g:1,done:true},{t:'メルカリ 毎日くじ',p:'mercari',g:3,done:true},
 {t:'リクルート アンケート',p:'recruit',g:10,done:false},{t:'ANA ゲーム de マイル',p:'ana',g:5,done:false}],
jobs:[
 {name:'楽天 くじ・検索まわり',p:'rakuten',on:true,at:'毎朝 6:00',last:'今日 6:02',ok:true,got:'+6pt'},
 {name:'JRE POINT ログイン',p:'jre',on:true,at:'毎朝 6:10',last:'今日 6:10',ok:true,got:'+1pt'},
 {name:'メルカリ 毎日くじ',p:'mercari',on:true,at:'毎朝 6:20',last:'今日 6:21',ok:true,got:'+3pt'},
 {name:'リクルート アンケート',p:'recruit',on:true,at:'毎日 12:00',last:'昨日 12:04',ok:false,got:'ログイン切れ'},
 {name:'ANA ゲーム de マイル',p:'ana',on:false,at:'毎日 21:00',last:'11/28 21:00',ok:true,got:'+5マイル'},
 {name:'期限チェック（全8件）',p:null,on:true,at:'毎朝 7:00',last:'今日 7:00',ok:true,got:'4件が30日以内'}],
log:[['12/04 07:00','期限チェック','30日以内が4件',true],['12/04 06:21','メルカリ 毎日くじ','+3pt',true],['12/04 06:10','JRE POINT ログイン','+1pt',true],['12/04 06:02','楽天 くじ・検索','+6pt',true],['12/03 12:04','リクルート アンケート','ログイン切れで停止',false],['12/03 06:02','楽天 くじ・検索','+5pt',true]],
offers:[
 {name:'リクルートカード 新規入会',p:'recruit',rate:'1.2%',bonus:6000,st:'未申込'},
 {name:'楽天カード 新規入会',p:'rakuten',rate:'1.0%',bonus:5000,st:'審査中'},
 {name:'JRE CARD 新規入会',p:'jre',rate:'1.5%（駅ビル3.5%）',bonus:5000,st:'未申込'},
 {name:'PayPay銀行 口座開設',p:'paypaybank',rate:'—',bonus:1000,st:'付与済'},
 {name:'メルカード 新規入会',p:'mercari',rate:'1.0〜4.0%',bonus:3000,st:'付与待ち'}],
routes:[
 {from:'楽天ポイント',to:'ANAマイル',rate:'2pt → 1マイル',val:0.75,note:'50pt単位'},
 {from:'リクルートポイント',to:'Pontaポイント',rate:'1pt → 1pt',val:1,note:'即時'},
 {from:'JRE POINT',to:'Suicaチャージ',rate:'1pt → 1円',val:1,note:'1pt単位'},
 {from:'WAON POINT',to:'電子マネーWAON',rate:'1pt → 1円',val:1,note:'店頭端末かアプリ'},
 {from:'ANAマイル',to:'ANA SKYコイン',rate:'1マイル → 1〜1.7コイン',val:1.5,note:'1万マイル以上で1.5倍'}],
fill:[
 {p:'mercari',amt:380,how:'次のメルカリ購入にそのまま充当',by:'12/10'},
 {p:'rakuten',amt:1850,how:'楽天ペイで日用品（ドラッグストア）に充当',by:'12/15'},
 {p:'ana',amt:2400,how:'ANA SKYコインに交換（1.5倍で3,600円分）',by:'12/31'},
 {p:'waon',amt:1742,how:'イオンで1回だけWAON払いして期限を延ばす',by:'12/31'}],
profile:[['氏名','山田 しげる（サンプル）'],['フリガナ','ヤマダ シゲル'],['生年月日','1990-04-17'],['郵便番号','130-0013'],['住所','東京都墨田区錦糸 1-2-3'],['電話','090-0000-0000'],['メール','shige@example.com'],['勤務先','自営業']],
links:[['楽天','メール＋パスワード（キーチェーン）','2段階認証あり'],['JRE POINT','JRE ID','Suica 2枚を登録済み'],['ANA','お得意様番号','PINは本人のみ'],['リクルート','リクルートID','12/03にログイン切れ'],['メルカリ','電話番号','SMS認証']],
notif:[['期限30日前に知らせる',true],['期限7日前にもう一度',true],['自動収穫の失敗',true],['毎朝の収穫まとめ',false],['新しいおすすめ案件',false]]};
D.yenOf=p=>Math.round(p.bal*p.yen);D.total=()=>D.pts.reduce((s,p)=>s+D.yenOf(p),0);
D.days=s=>s?Math.round((new Date(s)-new Date(D.today))/864e5):null;
D.soon=()=>D.pts.filter(p=>p.exp).sort((a,b)=>D.days(a.exp)-D.days(b.exp));
D.P=id=>D.pts.find(p=>p.id===id);D.n=v=>v.toLocaleString('ja-JP');D.md=s=>{const[,m,d]=s.split('-');return +m+'/'+ +d};
