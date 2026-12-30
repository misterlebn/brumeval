import creatures as C,best1,best2,best3,best4,best5
ORDRE='moussard sylvard sequoiard cendrelle beliardent magmarechal ondelin mareval abyssire herbelette fauchelette noisard casquenoix feuillarve papillune pissenplume soufflaigle truffin sanglouton gresillon scarabeclair grelotin grandbourdon hulotin minuitier grenoclac batracordeon nenucrabe crabaldaquin cairnou cairnivore menhirsute lanterlune phareole criolon epouvantin sporin amanitor limaluire escarboucle viperine basiliane toilune arachnuit feufollin grandfollet mouettard goelair hippolin hippocorne selnou grossel tortille carapharos raitoile roselaire lezambre salamambre scorpince scorferon enclumeau martaupe fenneclat renardent vautombre flocochon mammouflon givrelin lievrimas louvelin loubise chauverre nuagneau cumulaine carillion baleinuage vapelet vouivreau vouivrombre miroitin etouffin grandmutis dolu remi fasol herondine cendretaure libellorage brumecerf aubeclore vesprit origong echoline'.split()
FN={}
for d in(C.SPEC,best1.B1,best2.B2,best3.B3,best4.B4,best5.B5):FN.update(d)
assert len(ORDRE)==93 and all(n in FN for n in ORDRE),[n for n in ORDRE if n not in FN]
assert set(FN)==set(ORDRE),set(FN)-set(ORDRE)
