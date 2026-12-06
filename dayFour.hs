import Data.List

split :: String -> Int -> [String]
split "" _ = []
split s l = take l (filler s l) : split (drop l (filler s l)) l

filler :: String -> Int -> String
filler s l = if (length s) < l then filler (s++"?") l else s

colCheck :: [String] -> [String]
colCheck [] = []
colCheck (x:xs) = take 1 x : colCheck xs

loopCheck :: [String] -> [[String]]
loopCheck [] = []
loopCheck ("":_) = []
loopCheck (x:xs) = colCheck (x:xs) : loopCheck (drop 1 x : [drop 1 y | y <- xs])

lineCheck :: [String] -> String -> Bool
lineCheck [] s = True
lineCheck (a:as) "?" = True && (lineCheck as a)
lineCheck("?":as) s = True && (lineCheck as s)
lineCheck (a:as) s = (a == s) && (lineCheck as s)

fullCheck :: [[String]] -> Bool
fullCheck [] = True
fullCheck (a:as) = lineCheck a "?" && fullCheck as

count :: [String] -> Int -> Int
count [] _ = 0
count (s:ss) n = if fullCheck (loopCheck (split s n)) then n + (count ss 1) else count (s:ss) (n+1)

partOne :: String -> IO Int
partOne s = do
            str <- readFile s
            return (count (lines str) 1)

lstStr :: [String] -> String
lstStr [] = ""
lstStr (s:ss) = s ++ lstStr ss

partTwo :: String -> IO Int
partTwo s = do
            str <- readFile s
            return (count [(lstStr (lines str))] 1)