import type { Meta, StoryObj } from "@storybook/react";
import React from "react";
import CommonPagination from "@/components/common/pagination/Pagination";

const meta: Meta<typeof CommonPagination> = {
  title: "Components/Common/Pagination",
  component: CommonPagination,
  parameters: {
    layout: "padded",
  },
};

export default meta;
type Story = StoryObj<typeof CommonPagination>;

export const Basic: Story = {
  args: {
    count: 189,
    pageSize: 10,
    defaultPage: 1,
  },
};

export const MediumOutline: Story = {
  render: function Controlled(args) {
    const [page, setPage] = React.useState(args.page ?? 3);
    return (
      <CommonPagination
        {...args}
        page={page}
        onPageChange={setPage}
        count={120}
        pageSize={20}
        size="md"
        variant="outline"
      />
    );
  },
};
