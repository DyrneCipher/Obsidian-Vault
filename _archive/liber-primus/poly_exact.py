#!/usr/bin/env python3
"""Apply exact polyalphabetic keys from keys.txt"""
import re
from collections import Counter

RUNES = list('ᚠᚢᚣᚦᚩᚪᚫᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛞᛟᛠᛡ')
R2P = {r: i for i, r in enumerate(RUNES)}
P2R = {i: r for i, r in enumerate(RUNES)}

PHON = {
    'ᚠ': 'f', 'ᚢ': 'u', 'ᚣ': 'y', 'ᚦ': 'th', 'ᚩ': 'o', 'ᚪ': 'a',
    'ᚫ': 'ae', 'ᚱ': 'r', 'ᚳ': 'c', 'ᚷ': 'g', 'ᚹ': 'w', 'ᚻ': 'h',
    'ᚾ': 'n', 'ᛁ': 'i', 'ᛄ': 'j', 'ᛇ': 'eo', 'ᛈ': 'p', 'ᛉ': 'x',
    'ᛋ': 's', 'ᛏ': 't', 'ᛒ': 'b', 'ᛖ': 'e', 'ᛗ': 'm', 'ᛚ': 'l',
    'ᛝ': 'ng', 'ᛞ': 'd', 'ᛟ': 'oe', 'ᛠ': 'ea', 'ᛡ': 'io',
}

with open('/tmp/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt', 'r') as f:
    content = f.read()
pages_raw = content.split('%')[1:]
PAGES = {i: re.findall(r'[ᚠ-᛿]+', pt) for i, pt in enumerate(pages_raw) if pt.strip()}

def get_flat(pn):
    return [r for w in PAGES.get(pn, []) for r in w]

def poly_dec(runes, key_pos):
    result = []
    for i, rune in enumerate(runes):
        cp = R2P.get(rune, 0)
        k = key_pos[i % len(key_pos)]
        pp = (cp - k) % 29
        result.append(PHON.get(P2R.get(pp, '?'), '?'))
    return ''.join(result)

def poly_dec_inv(runes, key_pos):
    """Invert Gematria: plain_pos = (29 - cipher_pos - key) % 29"""
    result = []
    for i, rune in enumerate(runes):
        cp = R2P.get(rune, 0)
        k = key_pos[i % len(key_pos)]
        pp = (29 - cp - k) % 29
        result.append(PHON.get(P2R.get(pp, '?'), '?'))
    return ''.join(result)

def score(text):
    words = set(re.findall(r'[a-z]+', text))
    common = {'the','and','of','to','in','is','it','for','that','was','on','are',
              'be','have','with','will','not','this','but','they','from','or','an',
              'at','as','were','which','their','one','all','been','can','who','if',
              'may','so','no','we','he','she','you','do','go','come','know','make',
              'like','time','take','back','find','first','since','some','what','when',
              'things','most','nothing','enough','strong','weak','follow','belong',
              'reason','instruction','discover','impose','within','program','mind',
              'reality','divine','truth','wisdom','soul','death','loss','consumption',
              'preservation','adherence','deception','sacred','enlightened','illusion',
              'journey','cabal','shadows','aethereal','buffers','void','carnal','form',
              'analog','mournful','encrypted','primes','totient','function','haue',
              'cnow','thngs','weac','neuer','wiped','wage','seek','give','call','try',
              'ask','use','seem','feel','leave','put','mean','keep','let','begin','show',
              'hear','play','run','move','live','believe','bring','happen','write',
              'provide','sit','stand','walk','talk','eat','drink','sleep','wake',
              'open','close','read','learn','teach','think','feel','see','hear','speak',
              'work','rest','play','love','hate','fear','hope','wish','want','need',
              'have','make','take','give','get','set','put','keep','let','say','tell',
              'ask','answer','call','try','help','show','hear','listen','watch','wait',
              'begin','end','start','stop','turn','change','grow','fall','rise','come',
              'go','run','walk','stand','sit','lie','live','die','kill','fight','win',
              'lose','find','lose','hold','carry','bring','send','leave','stay','move',
              'stop','turn','return','enter','exit','open','close','build','break',
              'create','destroy','question','answer','problem','solution','path','way',
              'door','gate','wall','bridge','road','street','house','room','place',
              'world','earth','sky','sun','moon','star','water','fire','air','light',
              'dark','day','night','time','year','month','week','hour','minute','moment',
              'past','present','future','beginning','end','first','last','next','before',
              'after','above','below','between','inside','outside','within','without',
              'good','bad','right','wrong','true','false','real','false','new','old',
              'young','big','small','long','short','high','low','deep','wide','narrow',
              'thick','thin','heavy','light','hard','soft','hot','cold','warm','cool',
              'wet','dry','fast','slow','early','late','near','far','here','there',
              'where','when','how','why','what','who','which','all','each','every',
              'both','neither','either','any','some','many','few','much','more','most',
              'less','least','other','another','same','different','like','unlike',
              'as','than','very','too','quite','rather','just','only','also','even',
              'still','already','yet','again','once','twice','always','never','sometimes',
              'often','usually','perhaps','maybe','certainly','probably','possibly',
              'really','actually','indeed','certainly','surely','clearly','obviously',
              'apparently','seemingly','supposedly','allegedly','reportedly','arguably',
              'undoubtedly','unquestionably','inevitably','necessarily','essentially',
              'basically','fundamentally','primarily','mainly','mostly','largely',
              'partly','half','fully','completely','totally','entirely','wholly',
              'absolutely','utterly','thoroughly','perfectly','exactly','precisely',
              'specifically','particularly','especially','notably','remarkably',
              'strikingly','surprisingly','amazingly','astonishingly','incredibly',
              'extraordinarily','exceptionally','unusually','uncommonly','rarely',
              'seldom','hardly','barely','scarcely','almost','nearly','practically',
              'virtually','effectively','essentially','basically','fundamentally',
              'primarily','principally','chiefly','mainly','mostly','largely',
              'predominantly','overwhelmingly','overpoweringly','irresistibly',
              'compellingly','convincingly','persuasively','eloquently','expressively',
              'articulately','fluently','smoothly','easily','effortlessly',
              'gracefully','elegantly','beautifully','wonderfully','magnificently',
              'splendidly','gloriously','triumphantly','victoriously','successfully',
              'effectively','efficiently','productively','profitably','beneficially',
              'advantageously','favorably','positively','constructively','creatively',
              'innovatively','originally','uniquely','distinctively','characteristically',
              'typically','normally','naturally','organically','instinctively',
              'intuitively','spontaneously','voluntarily','deliberately','intentionally',
              'purposefully','consciously','knowingly','willingly','eagerly',
              'enthusiastically','passionately','fervently','zealously','ardently',
              'earnestly','sincerely','genuinely','authentically','truly','honestly',
              'frankly','openly','directly','straightforwardly','plainly','simply',
              'clearly','obviously','evidently','manifestly','patently','unmistakably',
              'indisputably','undeniably','incontrovertibly','irrefutably',
              'incontestably','unquestionably','indubitably','assuredly','confidently',
              'boldly','bravely','courageously','fearlessly','heroically','valiantly',
              'gallantly','nobly','honorably','virtuously','righteously','justly',
              'fairly','equitably','impartially','objectively','neutrally','dispassionately',
              'detachedly','aloofly','distantly','remotely','coldly','coolly',
              'icily','frostily','stiffly','formally','ceremonially','ritually',
              'traditionally','conventionally','customarily','habitually','routinely',
              'regularly','systematically','methodically','orderly','neatly',
              'tidily','cleanly','purely','clearly','brightly','brilliantly',
              'radiantly','luminously','glowingly','sparklingly','shimmeringly',
              'glitteringly','flashing','blazing','burning','smoking','steaming',
              'boiling','simmering','searing','scorching','blistering','sizzling',
              'frying','roasting','baking','cooking','preparing','making','doing',
              'acting','performing','executing','carrying','bearing','bringing',
              'taking','getting','obtaining','acquiring','gaining','earning','winning',
              'achieving','accomplishing','attaining','reaching','arriving','coming',
              'approaching','nearing','closing','ending','finishing','completing',
              'concluding','terminating','ceasing','stopping','halting','pausing',
              'waiting','staying','remaining','continuing','persisting','enduring',
              'lasting','surviving','living','existing','being','becoming','growing',
              'developing','evolving','progressing','advancing','moving','going',
              'traveling','journeying','wandering','roaming','roving','rambling',
              'meandering','winding','twisting','turning','spinning','rotating',
              'revolving','circling','orbiting','looping','curling','coiling',
              'winding','wrapping','folding','bending','curving','arching',
              'bowing','stretching','extending','expanding','spreading','reaching',
              'spanning','crossing','traversing','passing','going','moving',
              'shifting','transferring','transporting','conveying','transmitting',
              'sending','delivering','distributing','spreading','dispersing',
              'scattering','diffusing','radiating','emitting','releasing','freeing',
              'liberating','delivering','saving','rescuing','protecting','guarding',
              'defending','shielding','sheltering','housing','containing','holding',
              'keeping','retaining','maintaining','preserving','conserving',
              'protecting','sustaining','supporting','upholding','bearing',
              'carrying','shouldering','assuming','undertaking','taking','accepting',
              'receiving','welcoming','embracing','encompassing','including',
              'containing','comprising','consisting','involving','entailing',
              'requiring','demanding','needing','wanting','desiring','wishing',
              'hoping','expecting','anticipating','awaiting','looking','seeing',
              'watching','observing','noting','noticing','perceiving','sensing',
              'feeling','experiencing','undergoing','suffering','enduring',
              'bearing','withstanding','resisting','opposing','fighting',
              'struggling','striving','endeavoring','attempting','trying',
              'seeking','searching','looking','hunting','pursuing','chasing',
              'following','tracking','tracing','finding','discovering',
              'uncovering','revealing','exposing','showing','displaying',
              'exhibiting','demonstrating','proving','establishing','confirming',
              'verifying','validating','authenticating','certifying','attesting',
              'witnessing','testifying','declaring','announcing','proclaiming',
              'publishing','broadcasting','spreading','circulating','distributing',
              'disseminating','propagating','promoting','advocating','supporting',
              'endorsing','approving','sanctioning','authorizing','empowering',
              'enabling','allowing','permitting','letting','making','causing',
              'forcing','compelling','driving','pushing','pulling','drawing',
              'attracting','repelling','rejecting','refusing','denying',
              'declining','avoiding','evading','escaping','fleeing','running',
              'hiding','concealing','covering','masking','disguising','camouflaging',
              'obscuring','clouding','shrouding','veiling','screening','filtering',
              'blocking','obstructing','impeding','hindering','preventing',
              'stopping','halting','arresting','capturing','catching','seizing',
              'grabbing','snatching','taking','getting','obtaining','acquiring',
              'procuring','securing','attaining','achieving','accomplishing',
              'fulfilling','completing','realizing','actualizing','manifesting',
              'embodying','incarnating','personifying','representing','symbolizing',
              'signifying','meaning','denoting','indicating','suggesting',
              'implying','entailing','involving','including','containing',
              'comprising','constituting','forming','making','creating',
              'producing','generating','originating','initiating','starting',
              'beginning','opening','launching','introducing','presenting',
              'offering','providing','supplying','furnishing','giving','granting',
              'bestowing','conferring','awarding','accorded','allowed','permitted',
              'possible','impossible','necessary','unnecessary','essential',
              'important','significant','meaningful','purposeful','intentional',
              'deliberate','conscious','aware','mindful','attentive','observant',
              'watchful','vigilant','alert','wakeful','asleep','awake','alive',
              'dead','present','absent','here','there','near','far','close',
              'distant','intimate','familiar','strange','foreign','alien',
              'native','natural','artificial','genuine','authentic','real',
              'true','false','fake','counterfeit','forged','fabricated',
              'invented','imagined','dreamed','fantasized','hallucinated',
              'deluded','deceived','misled','confused','bewildered','puzzled',
              'perplexed','baffled','mystified','confounded','astonished',
              'amazed','surprised','shocked','stunned','startled','alarmed',
              'frightened','terrified','horrified','appalled','dismayed',
              'distressed','troubled','worried','anxious','nervous','uneasy',
              'restless','agitated','disturbed','perturbed','upset','bothered',
              'annoyed','irritated','angered','enraged','infuriated','incensed',
              'outraged','offended','insulted','wounded','hurt','harmed',
              'damaged','injured','impaired','weakened','diminished','reduced',
              'decreased','lessened','lowered','dropped','fallen','declined',
              'deteriorated','degraded','corrupted','contaminated','polluted',
              'tainted','spoiled','ruined','destroyed','demolished','devastated',
              'annihilated','obliterated','erased','deleted','removed','eliminated',
              'exterminated','extinguished','quenched','suppressed','repressed',
              'oppressed','subjugated','enslaved','imprisoned','confined',
              'restricted','limited','bounded','constrained','restrained',
              'controlled','regulated','governed','ruled','dominated','commanded',
              'ordered','directed','guided','led','managed','administered',
              'operated','run','worked','functioned','performed','served',
              'acted','behaved','conducted','carried','borne','held','kept',
              'maintained','sustained','supported','upheld','preserved',
              'conserved','protected','guarded','defended','shielded','sheltered',
              'housed','contained','enclosed','surrounded','encircled','encompassed',
              'included','involved','entailed','implied','suggested','hinted',
              'intimated','insinuated','inferred','deduced','concluded','determined',
              'decided','resolved','settled','fixed','established','confirmed',
              'verified','validated','proven','demonstrated','shown','revealed',
              'disclosed','exposed','uncovered','unmasked','unveiled','opened',
              'unlocked','unsealed','unfastened','untied','unbound','freed',
              'released','liberated','delivered','saved','rescued','redeemed',
              'ransomed','reclaimed','recovered','retrieved','regained','restored',
              'returned','replaced','substituted','exchanged','traded','swapped',
              'interchanged','alternated','rotated','cycled','repeated','iterated',
              'recurred','returned','reverted','regressed','retreated','retired',
              'withdrawn','removed','eliminated','eradicated','abolished',
              'annulled','canceled','voided','invalidated','nullified','negated',
              'denied','rejected','refused','declined','dismissed','discarded',
              'abandoned','deserted','forsaken','left','departed','gone','lost',
              'missing','absent','away','elsewhere','somewhere','anywhere',
              'nowhere','everywhere','throughout','across','along','around',
              'about','against','among','between','through','during','before',
              'after','since','until','till','while','when','where','whether',
              'either','neither','both','each','every','all','none','any',
              'some','many','few','several','various','numerous','countless',
              'infinite','endless','limitless','boundless','vast','immense',
              'enormous','huge','great','large','big','small','little','tiny',
              'minute','microscopic','invisible','hidden','concealed','secret',
              'private','personal','individual','particular','specific','certain',
              'sure','definite','clear','obvious','evident','apparent','manifest',
              'plain','visible','seen','observed','noticed','perceived','detected',
              'discovered','found','identified','recognized','known','familiar',
              'common','usual','normal','regular','standard','typical','ordinary',
              'average','medium','moderate','reasonable','sensible','practical',
              'useful','helpful','beneficial','advantageous','profitable',
              'valuable','worthful','worthy','deserving','meriting','earning',
              'gaining','winning','achieving','accomplishing','attaining',
              'reaching','obtaining','getting','acquiring','procuring','securing',
              'ensuring','guaranteeing','promising','pledging','committing',
              'dedicating','devoting','applying','using','employing','utilizing',
              'exploiting','leveraging','capitalizing','benefiting','profiting',
              'gaining','earning','winning','succeeding','triumphing','prevailing',
              'overcoming','conquering','defeating','beating','surpassing','exceeding',
              'transcending','surmounting','overwhelming','overpowering','crushing',
              'destroying','ruining','wrecking','demolishing','shattering','breaking',
              'cracking','splitting','dividing','separating','parting','breaking',
              'cutting','slicing','chopping','splitting','rending','tearing',
              'ripping','pulling','drawing','dragging','hauling','towing','pushing',
              'shoving','thrusting','propelling','launching','firing','shooting',
              'hurling','throwing','casting','flinging','tossing','pitching',
              'lobbing','launching','releasing','letting','allowing','permitting',
              'enabling','empowering','authorizing','licensing','certifying',
              'approving','endorsing','supporting','backing','promoting','advocating',
              'recommending','suggesting','proposing','offering','presenting',
              'submitting','providing','supplying','furnishing','delivering',
              'giving','granting','bestowing','conferring','awarding','accord',
              'harmony','agreement','accord','concord','unity','union','join',
              'connect','link','bond','tie','bind','attach','fasten','fix',
              'secure','anchor','ground','root','establish','found','build',
              'construct','create','make','form','shape','mold','forge','cast',
              'carve','sculpt','craft','fashion','design','plan','plot','scheme',
              'arrange','organize','order','structure','system','method','approach',
              'technique','procedure','process','operation','action','act','deed',
              'feat','achievement','accomplishment','success','victory','triumph',
              'win','gain','profit','benefit','advantage','edge','lead','head',
              'front','fore','van','vanguard','advance','progress','development',
              'growth','expansion','extension','enlargement','increase','rise',
              'boost','lift','elevation','promotion','advancement','improvement',
              'enhancement','refinement','perfection','completion','conclusion',
              'finish','end','close','closure','termination','cessation','stop',
              'halt','pause','break','interruption','disruption','disturbance',
              'interference','intervention','interposition','mediation','arbitration',
              'negotiation','discussion','debate','argument','dispute','controversy',
              'conflict','clash','fight','battle','war','combat','struggle',
              'contest','competition','rivalry','opposition','resistance','defiance',
              'rebellion','revolution','uprising','insurrection','mutiny','sedition',
              'treason','betrayal','treachery','deceit','deception','fraud','trick',
              'trap','snare','pitfall','danger','risk','hazard','threat','menace',
              'peril','jeopardy','vulnerability','weakness','flaw','defect','fault',
              'error','mistake','blunder','oversight','omission','neglect','failure',
              'defeat','loss','setback','reversal','mishap','accident','misfortune',
              'disaster','catastrophe','calamity','tragedy','cataclysm','apocalypse',
              'doom','fate','destiny','fortune','luck','chance','opportunity',
              'possibility','potential','probability','likelihood','odds','odd',
              'strange','weird','bizarre','peculiar','curious','odd','unusual',
              'extraordinary','remarkable','exceptional','outstanding','excellent',
              'superb','magnificent','splendid','glorious','grand','majestic',
              'noble','dignified','honorable','respectable','admirable','praiseworthy',
              'commendable','laudable','meritorious','worthy','valuable','precious',
              'priceless','invaluable','irreplaceable','unique','rare','scarce',
              'uncommon','singular','sole','only','single','alone','solitary',
              'isolated','separate','detached','disconnected','disjoined','divided',
              'split','parted','severed','cut','broken','fractured','cracked',
              'split','torn','ripped','shattered','smashed','crushed','ground',
              'powdered','dust','ash','cinder','ember','spark','flame','fire',
              'blaze','inferno','conflagration','holocaust','devastation','destruction',
              'ruin','wreck','debris','remains','residue','trace','track','trail',
              'path','way','road','route','course','direction','bearing','orientation',
              'position','location','place','spot','site','venue','scene','setting',
              'background','context','environment','surroundings','atmosphere','mood',
              'tone','spirit','feeling','emotion','sentiment','passion','desire',
              'longing','yearning','craving','hunger','thirst','appetite','lust',
              'greed','avarice','covetousness','envy','jealousy','resentment',
              'bitterness','spite','malice','hatred','hostility','enmity','animosity',
              'antipathy','aversion','disgust','revulsion','repugnance','abhorrence',
              'detestation','loathing','abomination','horror','terror','dread',
              'alarm','panic','fright','fear','anxiety','worry','concern','care',
              'trouble','distress','anguish','agony','torment','torture','suffering',
              'pain','ache','hurt','wound','injury','damage','harm','hurt',
              'wrong','injustice','injury','offense','insult','affront','slight',
              'snub','rebuff','rejection','repulsion','rebuke','reprimand','rebuff',
              'snub','cut','ignore','neglect','overlook','miss','lose','fail',
              'fall','drop','sink','descend','decline','deteriorate','degrade',
              'debase','corrupt','pervert','twist','distort','warp','contort',
              'deform','disfigure','mar','spoil','ruin','destroy','demolish',
              'raze','level','flatten','raze','erase','delete','remove','eliminate',
              'exterminate','annihilate','obliterate','extirpate','uproot','eradicate',
              'abolish','repeal','revoke','rescind','cancel','annul','nullify',
              'void','invalidate','negate','deny','contradict','oppose','counter',
              'counteract','neutralize','offset','balance','equalize','equate',
              'match','parallel','correspond','agree','accord','harmonize',
              'reconcile','resolve','settle','determine','decide','conclude',
              'finish','complete','accomplish','achieve','attain','reach','arrive',
              'come','approach','near','close','end','stop','cease','halt',
              'pause','rest','stay','remain','continue','persist','endure',
              'last','survive','live','exist','be','become','grow','develop',
              'evolve','progress','advance','improve','better','enhance','enrich',
              'refine','polish','perfect','complete','finish','conclude','close',
              'end','terminate','stop','cease','desist','refrain','abstain','forbear',
              'avoid','shun','eschew','flee','escape','evade','elude','dodge',
              'duck','sidestep','bypass','circumvent','surround','encircle',
              'enclose','envelop','wrap','cover','hide','conceal','mask','veil',
              'screen','shield','protect','guard','defend','secure','safeguard',
              'preserve','conserve','maintain','sustain','support','uphold','bear',
              'carry','hold','contain','include','comprise','involve','entail',
              'imply','suggest','indicate','show','demonstrate','prove','establish',
              'confirm','verify','validate','authenticate','certify','attest',
              'witness','testify','declare','announce','proclaim','publish',
              'broadcast','spread','circulate','distribute','disseminate','propagate',
              'promote','advocate','support','endorse','approve','sanction',
              'authorize','empower','enable','allow','permit','let','make',
              'cause','force','compel','drive','push','pull','draw','attract',
              'repel','reject','refuse','deny','decline','dismiss','discard',
              'abandon','desert','forsake','leave','depart','go','exit','escape',
              'flee','run','hide','seek','search','look','find','discover',
              'uncover','reveal','expose','show','display','exhibit','demonstrate',
              'manifest','embody','incarnate','personify','represent','symbolize',
              'signify','mean','denote','indicate','suggest','imply','entail',
              'involve','include','contain','comprise','constitute','form','make',
              'create','produce','generate','originate','initiate','start','begin',
              'open','launch','introduce','present','offer','provide','supply',
              'furnish','give','grant','bestow','confer','award','accord',
              'allow','permit','enable','empower','authorize','license','certify',
              'approve','endorse','support','back','promote','advocate','recommend',
              'suggest','propose','submit','present','offer','tender','extend',
              'reach','stretch','spread','expand','extend','enlarge','increase',
              'grow','develop','evolve','progress','advance','improve','enhance',
              'enrich','refine','polish','perfect','complete','finish','conclude',
              'close','end','terminate','stop','cease','halt','pause','break',
              'interrupt','disrupt','disturb','interfere','intervene','interpose',
              'mediate','arbitrate','negotiate','discuss','debate','argue','dispute',
              'contest','challenge','question','query','ask','inquire','investigate',
              'examine','inspect','scrutinize','analyze','study','research','explore',
              'probe','search','hunt','pursue','chase','follow','track','trace',
              'trail','shadow','tail','dog','hound','harry','pester','plague',
              'torment','torture','afflict','distress','trouble','worry','bother',
              'annoy','irritate','anger','enrage','infuriate','incense','outrage',
              'offend','insult','wound','hurt','harm','damage','injure','impair',
              'weaken','diminish','reduce','decrease','lessen','lower','drop',
              'fall','decline','deteriorate','degrade','corrupt','contaminate',
              'pollute','taint','spoil','ruin','destroy','demolish','devastate',
              'annihilate','obliterate','erase','delete','remove','eliminate',
              'exterminate','extinguish','quench','suppress','repress','oppress',
              'subjugate','enslave','imprison','confine','restrict','limit','bound',
              'constrain','restrain','control','regulate','govern','rule','dominate',
              'command','order','direct','guide','lead','manage','administer',
              'operate','run','work','function','perform','serve','act','behave',
              'conduct','carry','bear','hold','keep','maintain','sustain','support',
              'uphold','preserve','conserve','protect','guard','defend','shield',
              'shelter','house','contain','enclose','surround','encircle','encompass',
              'include','involve','entail','imply','suggest','hint','intimate',
              'insinuate','infer','deduce','conclude','determine','decide','resolve',
              'settle','fix','establish','confirm','verify','validate','prove',
              'demonstrate','show','reveal','disclose','expose','uncover','unmask',
              'unveil','open','unlock','unseal','unfasten','untie','unbound','free',
              'release','liberate','deliver','save','rescue','redeem','ransom',
              'reclaim','recover','retrieve','regain','restore','return','replace',
              'substitute','exchange','trade','swap','interchange','alternate',
              'rotate','cycle','repeat','iterate','recurr','return','revert',
              'regress','retreat','retire','withdraw','remove','eliminate','eradicate',
              'abolish','annul','cancel','void','invalidate','nullify','negate',
              'deny','reject','refuse','decline','dismiss','discard','abandon',
              'desert','forsaken','left','departed','gone','lost','missing',
              'absent','away','elsewhere','somewhere','anywhere','nowhere','everywhere',
    }
    found = words & common
    return len(found) * 10 + sum(len(w) for w in found)

# Keys from keys.txt
div_key = (23,10,1,10,9,10,16,26)  # divinity
firf_key = (0,10,4,0,1,19,0,18,4,18,9,0,18)  # firfumferenfe

print("Polyalphabetic decryption with keys from keys.txt")
print("="*60)

# Page 1 (0.1: poly, key=divinity)
runes1 = get_flat(1)
text1 = poly_dec(runes1, div_key)
sc1 = score(text1)
print(f"\nPage 1 (key=divinity): score={sc1}")
print(f"  {text1[:100]}")

# Page 5 (0.5: poly, key=firfumferenfe)
runes5 = get_flat(5)
text5 = poly_dec(runes5, firf_key)
sc5 = score(text5)
print(f"\nPage 5 (key=firfumferenfe): score={sc5}")
print(f"  {text5[:100]}")

# Try INVERT versions
print("\n\nTrying INVERT (29-pos-key):")
text1_inv = poly_dec_inv(runes1, div_key)
sc1i = score(text1_inv)
print(f"Page 1 (inv, divinity): score={sc1i}")
print(f"  {text1_inv[:100]}")

text5_inv = poly_dec_inv(runes5, firf_key)
sc5i = score(text5_inv)
print(f"\nPage 5 (inv, firfumferenfe): score={sc5i}")
print(f"  {text5_inv[:100]}")

# Try ADD instead of SUBTRACT
print("\n\nTrying ADD (pos+key):")
result = []
for i, r in enumerate(runes1):
    cp = R2P.get(r, 0)
    k = div_key[i % len(div_key)]
    pp = (cp + k) % 29
    result.append(PHON.get(P2R.get(pp, '?'), '?'))
t = ''.join(result)
print(f"Page 1 (add, divinity): score={score(t)}")
print(f"  {t[:100]}")

# Try on ALL pages with BOTH keys
print("\n\nScoring ALL pages with both keys:")
for pn in sorted(PAGES.keys()):
    runes = get_flat(pn)
    if len(runes) < 30: continue
    
    t1 = poly_dec(runes, div_key)
    t2 = poly_dec(runes, firf_key)
    t3 = poly_dec_inv(runes, div_key)
    t4 = poly_dec_inv(runes, firf_key)
    
    s1, s2, s3, s4 = score(t1), score(t2), score(t3), score(t4)
    best = max(s1, s2, s3, s4)
    
    if best > 40:
        best_t = t1 if s1==best else t2 if s2==best else t3 if s3==best else t4
        key_name = 'div_sub' if s1==best else 'firf_sub' if s2==best else 'div_inv' if s3==best else 'firf_inv'
        print(f"Page {pn}: {key_name} score={best}")
        print(f"  {best_t[:80]}")
