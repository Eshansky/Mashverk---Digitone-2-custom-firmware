const src=require('fs').readFileSync('make.cjs','utf8')
eval(src.split('const all=')[0]+ `
for(let j of [0,1,2,3]){
 let p=new Set()
 for(let n=0;n<19;n++)paste(p,25*(n%10)+2,2+Math.floor(n/10)*21,sprite(j+2,1,(n-9)*7),250,21)
 fs.writeFileSync('row'+j+'.png',image(p,250,42,5))
}`)
