import type { Meta, StoryObj } from "@storybook/react";
import { Text, Link as ChakraLink, HStack, Badge } from "@chakra-ui/react";
import AdminTable, {
  type AdminTableColumn,
} from "@/components/features/admin/AdminTable";

type Row = {
  id: string;
  name: string;
  url: string;
  description: string | null;
  tags?: string[];
  created_at: string;
};

const columns: AdminTableColumn<Row>[] = [
  {
    header: "사이트 이름",
    minW: "150px",
    cell: (row) => <Text fontWeight="bold">{row.name}</Text>,
  },
  {
    header: "사이트 주소",
    minW: "220px",
    cell: (row) => (
      <ChakraLink
        href={row.url}
        target="_blank"
        color="blue.600"
        _hover={{ textDecoration: "underline" }}
      >
        {row.url}
      </ChakraLink>
    ),
  },
  {
    header: "설명",
    minW: "180px",
    cell: (row) => (
      <Text
        maxW="200px"
        overflow="hidden"
        textOverflow="ellipsis"
        whiteSpace="nowrap"
      >
        {row.description ?? "-"}
      </Text>
    ),
  },
  {
    header: "태그",
    minW: "160px",
    cell: (row) =>
      row.tags && row.tags.length > 0 ? (
        <HStack gap="1" flexWrap="wrap">
          {row.tags.slice(0, 3).map((t, idx) => (
            <Badge key={idx} variant="subtle" fontSize="xs">
              {t}
            </Badge>
          ))}
          {row.tags.length > 3 && (
            <Badge variant="subtle" fontSize="xs">
              +{row.tags.length - 3}
            </Badge>
          )}
        </HStack>
      ) : (
        <Text color="gray.400">-</Text>
      ),
  },
  {
    header: "등록일",
    minW: "120px",
    textAlign: "end",
    cell: (row) => (
      <Text color="gray.600">
        {new Date(row.created_at).toLocaleDateString("ko-KR")}
      </Text>
    ),
  },
];

const data: Row[] = [
  {
    id: "1",
    name: "부산시청",
    url: "https://www.busan.go.kr",
    description: "부산광역시 공식 홈페이지",
    tags: ["공지", "보도자료", "채용"],
    created_at: "2024-01-01T00:00:00Z",
  },
  {
    id: "2",
    name: "서울시청",
    url: "https://www.seoul.go.kr",
    description: "서울특별시 공식 홈페이지",
    tags: ["공지"],
    created_at: "2024-01-02T00:00:00Z",
  },
];

const meta: Meta<typeof AdminTable<Row>> = {
  title: "Components/AdminTable",
  component: AdminTable<Row>,
  parameters: {
    layout: "padded",
  },
};

export default meta;
type Story = StoryObj<typeof AdminTable<Row>>;

export const Basic: Story = {
  args: {
    data,
    columns,
    variant: "outline",
  },
};

export const Empty: Story = {
  args: {
    data: [],
    columns,
    emptyText: "데이터가 없습니다.",
    variant: "outline",
  },
};
