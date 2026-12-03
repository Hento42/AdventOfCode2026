fLines :: String -> IO String
fLines s = readFile s

ioStr :: IO String -> IO [Int]
ioStr io = do
                s <- io
                let ls = lines s
                return (strInt ls)
                

strInt :: [String] -> [Int]
strInt [x] = [read x :: Int]
strInt (x:xs) = [read x :: Int] ++ strInt xs

dOne :: String -> IO [Int]
dOne s = do
            io <- ioStr (fLines s)
            return io

rmdups :: Eq a => [a] -> [a]
rmdups []     = []
rmdups (x:xs) = x : filter (/= x) (rmdups xs)

count :: Eq a => a -> [a] -> Int
count x xs = length (filter (== x) xs)

countAll :: [Int] -> [Int] -> [(Int,Int)]
countAll [x] ys = [(x , count x ys)]
countAll (x:xs) ys = [(x , count x ys)] ++ (countAll xs ys)

func :: IO [Int] -> IO [(Int,Int)]
func io = do
            is <- io
            return (countAll (rmdups is) is)

maxThree :: Int -> IO [(Int,Int)] -> IO [(Int,Int)]
maxThree n io = do
                is <- io
                let c = length (filter (\i -> getCount i > n) is)
                if c == 3 then return (filter (\i -> getCount i > n) is) else maxThree (n+1) io

multThree :: IO [(Int,Int)] -> IO Int
multThree io = do
                [(a,b),(c,d),(e,f)] <- io
                return (a*c*e)

getCount :: (Int,Int) -> Int
getCount (a,b) = b
            
partOne :: String -> IO Int
partOne s = multThree (maxThree 1 (func (dOne s)))



minThree :: Int -> IO [(Int,Int)] -> IO [(Int,Int)]
minThree n io = do
                is <- io
                let c = length (filter (\i -> getCount i < n) is)
                if c == 3 then return (filter (\i -> getCount i < n) is) else minThree (n+1) io

partTwo :: String -> IO Int
partTwo s = multThree (minThree 1 (func (dOne s)))
