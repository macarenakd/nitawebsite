import zipfile,re,sys,numpy as np,trimesh,os
from lxml import etree
NS='{http://schemas.microsoft.com/3dmanufacturing/core/2015/02}'
PNS='{http://schemas.microsoft.com/3dmanufacturing/production/2015/06}'
def T(s):
    if not s: return np.eye(4)
    v=list(map(float,s.split()));M=np.eye(4)
    M[:3,0]=v[0:3];M[:3,1]=v[3:6];M[:3,2]=v[6:9];M[:3,3]=v[9:12];return M
def meshes_in(z,path):
    out={}
    with z.open(path.lstrip('/')) as f:
        cur=None;V=[];F=[]
        for ev,el in etree.iterparse(f,events=('start','end')):
            tag=el.tag.replace(NS,'')
            if ev=='start' and tag=='object': cur=el.get('id');V=[];F=[]
            elif ev=='end' and tag=='vertex': V.append((float(el.get('x')),float(el.get('y')),float(el.get('z'))));el.clear()
            elif ev=='end' and tag=='triangle': F.append((int(el.get('v1')),int(el.get('v2')),int(el.get('v3'))));el.clear()
            elif ev=='end' and tag=='object':
                if V: out[cur]=(np.array(V),np.array(F))
                el.clear()
    return out
def load(fn):
    z=zipfile.ZipFile(fn);root=etree.fromstring(z.read('3D/3dmodel.model'))
    objs={}
    for o in root.iter(NS+'object'):
        comps=[(c.get(PNS+'path'),c.get('objectid'),T(c.get('transform'))) for c in o.iter(NS+'component')]
        objs[o.get('id')]=comps
    cache={};items=[]
    for it in root.iter(NS+'item'):
        oid=it.get('objectid');M=T(it.get('transform'));parts=[]
        for path,cid,CT in objs.get(oid,[]):
            if path not in cache: cache[path]=meshes_in(z,path)
            V,F=cache[path][cid];Vh=np.c_[V,np.ones(len(V))]@(M@CT).T
            parts.append(trimesh.Trimesh(Vh[:,:3],F,process=False))
        if parts: items.append((oid,trimesh.util.concatenate(parts)))
    return items
if __name__=='__main__':
    fn,tag=sys.argv[1],sys.argv[2]
    for oid,m in load(fn):
        b=m.bounds;print(tag,oid,len(m.faces),'bounds',np.round(b,1).tolist(),'size',np.round(b[1]-b[0],1).tolist())
        m.export(f'/home/claude/stl/out/{tag}_{oid}.stl')
