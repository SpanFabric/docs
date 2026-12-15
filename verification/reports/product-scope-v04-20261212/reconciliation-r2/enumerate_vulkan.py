import ctypes as c
from ctypes.util import find_library
import platform,os,glob,shutil,json
info=dict(os=platform.freedesktop_os_release()['PRETTY_NAME'],arch=platform.machine(),dxg=os.path.exists('/dev/dxg'),render_nodes=glob.glob('/dev/dri/render*'),tools={x:shutil.which(x) for x in ['vulkaninfo','nvidia-smi','meson','ninja','gcc']},libraries={x:find_library(x) for x in ['vulkan','dxgi','d3d11','virglrenderer']})
print(json.dumps(info))
if not info['libraries']['vulkan']: raise SystemExit(2)
v=c.CDLL(info['libraries']['vulkan'])
P=c.c_void_p
U=c.c_uint32
class Create(c.Structure):
    _fields_=[('sType',U),('next',P),('flags',U),('app',P),('layerCount',U),('layers',P),('extCount',U),('exts',P)]
inst=P()
rc=v.vkCreateInstance(c.byref(Create(1)),None,c.byref(inst))
print('vkCreateInstance',rc)
if rc: raise SystemExit(3)
try:
    n=U()
    rc=v.vkEnumeratePhysicalDevices(inst,c.byref(n),None)
    print('vkEnumeratePhysicalDevices',rc,n.value)
    if rc or not n.value: raise SystemExit(4)
    devices=(P*n.value)()
    rc=v.vkEnumeratePhysicalDevices(inst,c.byref(n),devices)
    if rc:raise SystemExit(5)
    for dev in devices[:n.value]:
        prop=(U*1024)()
        v.vkGetPhysicalDeviceProperties(P(dev),c.byref(prop))
        print(json.dumps(dict(name=c.string_at(c.addressof(prop)+20,256).split(bytes(1))[0].decode(),deviceType=prop[4],vendor=prop[2],device=prop[3])))
finally:
    v.vkDestroyInstance(inst,None)
